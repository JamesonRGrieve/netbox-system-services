# SPDX-License-Identifier: AGPL-3.0-or-later
"""SiteDefaults (N9): the typed home of the site-level DNS, NTP, syslog, SNMP and banner custom fields. Model,
REST API and filterset against a real test database (no mocks). Django has no type stubs here, so rows come through
netbox_services.orm and are typed Any."""

from __future__ import annotations

from typing import Any, ClassVar

from dcim.models import Site
from django.core.exceptions import ValidationError
from django.db import IntegrityError
from django.db.models import Model
from django.test import TestCase
from netbox_services.orm import all_of, manager
from utilities.testing import APIViewTestCases

from netbox_system_services.filtersets import SiteDefaultsFilterSet
from netbox_system_services.models import SiteDefaults


def make_site(name: str) -> Any:
    return manager(Site).create(name=name, slug=name.lower())


def unsaved(site: object, **fields: object) -> Any:
    """An unsaved SiteDefaults row for ``site``."""
    return SiteDefaults(site=site, **fields)


class SiteDefaultsModelTest(TestCase):
    def test_blank_by_default(self) -> None:
        """No field has a default value: a blank field means the reader's own default applies."""
        defaults = unsaved(make_site("Blank"))
        defaults.full_clean()
        self.assertEqual(defaults.dns_upstream, [])
        self.assertEqual(defaults.ntp_servers, [])
        self.assertEqual(defaults.syslog_host, "")
        self.assertIsNone(defaults.syslog_port)
        self.assertEqual(defaults.snmp_community_name, "")

    def test_one_per_site(self) -> None:
        """The last statement: the failed insert leaves only the test's own transaction to roll back."""
        site = make_site("Once")
        manager(SiteDefaults).create(site=site)
        with self.assertRaises(IntegrityError):
            manager(SiteDefaults).create(site=site)

    def test_str_names_the_site(self) -> None:
        self.assertEqual(str(unsaved(make_site("Named"))), "Named: defaults")

    def test_clean_normalizes_search_domain_and_ntp_servers(self) -> None:
        """B.Example.ORG. is stored as b.example.org, not rejected (design rule 11); NTP order is kept."""
        defaults = unsaved(
            make_site("Norm"),
            dns_search_domain=" Lan.Example.ORG. ",
            ntp_servers=["2.Pool.ntp.org", " ", "1.pool.ntp.org", "2.pool.ntp.org"],
        )
        defaults.full_clean()
        self.assertEqual(defaults.dns_search_domain, "lan.example.org")
        self.assertEqual(defaults.ntp_servers, ["2.pool.ntp.org", "1.pool.ntp.org"])

    def test_rejects_invalid_upstream_address(self) -> None:
        defaults = unsaved(make_site("BadIP"), dns_upstream=["192.0.2.1", "not-an-ip"])
        with self.assertRaises(ValidationError):
            defaults.full_clean()

    def test_port_or_transport_needs_a_host(self) -> None:
        site = make_site("Ports")
        for fields in ({"syslog_port": 514}, {"syslog_transport": "tcp"}, {"snmp_trap_port": 162}):
            with self.subTest(fields=fields), self.assertRaises(ValidationError):
                unsaved(site, **fields).full_clean()

    def test_rejects_out_of_range_port(self) -> None:
        defaults = unsaved(make_site("Range"), syslog_host="192.0.2.10", syslog_port=70000)
        with self.assertRaises(ValidationError):
            defaults.full_clean()


class SiteDefaultsAPITest(
    APIViewTestCases.GetObjectViewTestCase,
    APIViewTestCases.ListObjectsViewTestCase,
    APIViewTestCases.CreateObjectViewTestCase,
    APIViewTestCases.UpdateObjectViewTestCase,
    APIViewTestCases.DeleteObjectViewTestCase,
):
    create_data: ClassVar[Any]
    view_namespace = "plugins-api:netbox_system_services"
    model: type[Model] = SiteDefaults
    brief_fields: ClassVar[list[str]] = ["display", "id", "site", "url"]
    bulk_update_data: ClassVar[dict[str, object]] = {"snmp_contact": "noc@example.com"}

    @classmethod
    def setUpTestData(cls) -> None:
        sites = [make_site(f"Api{i}") for i in range(6)]
        manager(SiteDefaults).bulk_create([unsaved(s) for s in sites[:3]])
        cls.create_data = [
            {"site": sites[3].pk, "dns_upstream": ["192.0.2.53", "2001:db8::53"]},
            {"site": sites[4].pk, "ntp_servers": ["0.pool.ntp.org"], "syslog_host": "192.0.2.10", "syslog_port": 514},
            {"site": sites[5].pk, "snmp_community_name": "readonly", "snmp_location": "Rack 1"},
        ]

    def test_pipeline_contract(self) -> None:
        """The readers take a site's defaults by its slug and read these fields."""
        site = make_site("Contract")
        manager(SiteDefaults).create(
            site=site,
            dns_upstream=["192.0.2.53"],
            ntp_servers=["0.pool.ntp.org"],
            syslog_host="192.0.2.10",
            syslog_transport="tcp",
            snmp_trap_host="192.0.2.11",
        )
        self.add_permissions("netbox_system_services.view_sitedefaults")
        client: Any = self.client
        row: Any = client.get(f"{self._get_list_url()}?site=contract", **self.header).json()["results"][0]
        self.assertEqual(row["site"]["slug"], "contract")
        self.assertEqual(row["dns_upstream"], ["192.0.2.53"])
        self.assertEqual(row["ntp_servers"], ["0.pool.ntp.org"])
        self.assertEqual((row["syslog_host"], row["syslog_port"], row["syslog_transport"]), ("192.0.2.10", None, "tcp"))
        self.assertEqual(row["snmp_trap_host"], "192.0.2.11")

    def test_create_normalizes_search_domain_and_ntp_servers(self) -> None:
        self.add_permissions("netbox_system_services.add_sitedefaults")
        data = {
            "site": make_site("ApiNorm").pk,
            "dns_search_domain": "Lan.Example.ORG.",
            "ntp_servers": ["B.pool.ntp.org", "b.pool.ntp.org", "a.pool.ntp.org"],
        }
        client: Any = self.client
        response: Any = client.post(self._get_list_url(), data, format="json", **self.header)
        self.assertEqual(response.status_code, 201, response.content)
        self.assertEqual(response.json()["dns_search_domain"], "lan.example.org")
        self.assertEqual(response.json()["ntp_servers"], ["b.pool.ntp.org", "a.pool.ntp.org"])


class SiteDefaultsFilterSetTest(TestCase):
    def test_filters_by_site_and_search(self) -> None:
        a, b = make_site("FltA"), make_site("FltB")
        manager(SiteDefaults).create(site=a, dns_search_domain="a.example.com", syslog_transport="tls")
        manager(SiteDefaults).create(site=b, syslog_host="192.0.2.10")
        rows = all_of(SiteDefaults)
        cases: list[tuple[dict[str, object], Any]] = [
            ({"site": ["flta"]}, a),
            ({"site_id": [b.pk]}, b),
            ({"syslog_transport": "tls"}, a),
            ({"q": "a.example"}, a),
        ]
        for data, site in cases:
            with self.subTest(data=data):
                found: Any = SiteDefaultsFilterSet(data, rows).qs
                self.assertEqual(found.get().site, site)
