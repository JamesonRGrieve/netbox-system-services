# SPDX-License-Identifier: AGPL-3.0-or-later
"""Resolver zones, blocklists and DNSBL (N5, moved from netbox-pf): models, REST API and filtersets against a
real test database (no mocks)."""

from __future__ import annotations

from typing import Any, ClassVar

from django.core.exceptions import ValidationError
from django.db import IntegrityError, transaction
from django.db.models import Model
from django.test import TestCase
from netbox_dns.models import NameServer, Zone
from utilities.testing import APIViewTestCases, create_test_device

from netbox_system_services.filtersets import (
    ResolverBlocklistFilterSet,
    ResolverDnsblFilterSet,
    ResolverZoneFilterSet,
)
from netbox_system_services.models import ResolverBlocklist, ResolverDnsbl, ResolverZone


def make_zone(name: str) -> Any:
    """A real netbox_dns Zone: it needs an SOA MNAME nameserver and an SOA RNAME; the rest defaults on save."""
    ns, _ = NameServer.objects.get_or_create(name="ns1.example.net")
    return Zone.objects.create(name=name, soa_mname=ns, soa_rname=f"hostmaster.{name}")


class _PluginAPI:
    view_namespace: str = "plugins-api:netbox_system_services"


# --- models ---


class ResolverModelTest(TestCase):
    zone: Any
    device: Any

    @classmethod
    def setUpTestData(cls) -> None:
        cls.device = create_test_device("rm-fw")
        cls.zone = make_zone("rm.example.com")

    def test_zone_unique_per_device(self) -> None:
        ResolverZone.objects.create(device=self.device, zone=self.zone)
        with self.assertRaises(IntegrityError), transaction.atomic():
            ResolverZone.objects.create(device=self.device, zone=self.zone)

    def test_zone_str(self) -> None:
        self.assertEqual(str(ResolverZone(device=self.device, zone=self.zone)), "rm-fw: rm.example.com")

    def test_zone_detail_url(self) -> None:
        row = ResolverZone.objects.create(device=self.device, zone=self.zone)
        self.assertIn("/plugins/system-services/resolver-zones/", row.get_absolute_url())

    def test_blocklist_clean_dedupes_sorts_and_lowercases(self) -> None:
        bl = ResolverBlocklist(
            device=self.device, name="L", domains=["B.example.org.", "a.example.org", " b.example.org"]
        )
        bl.full_clean()
        self.assertEqual(bl.domains, ["a.example.org", "b.example.org"])

    def test_blocklist_clean_rejects_empty(self) -> None:
        with self.assertRaises(ValidationError):
            ResolverBlocklist(device=self.device, name="E", domains=["  "]).full_clean()

    def test_blocklist_rejects_invalid_domain(self) -> None:
        with self.assertRaises(ValidationError):
            ResolverBlocklist(device=self.device, name="X", domains=["not a domain"]).full_clean()

    def test_blocklist_name_unique_per_device(self) -> None:
        ResolverBlocklist.objects.create(device=self.device, name="DUP", domains=["a.example.org"])
        with self.assertRaises(IntegrityError), transaction.atomic():
            ResolverBlocklist.objects.create(device=self.device, name="DUP", domains=["b.example.org"])

    def test_dnsbl_defaults_off(self) -> None:
        d = ResolverDnsbl.objects.create(device=self.device)
        self.assertEqual((d.enabled, d.feeds, d.lists, d.whitelist, d.nxdomain), (False, [], [], [], False))

    def test_dnsbl_one_per_device(self) -> None:
        ResolverDnsbl.objects.create(device=self.device)
        with self.assertRaises(IntegrityError), transaction.atomic():
            ResolverDnsbl.objects.create(device=self.device)

    def test_dnsbl_clean_normalizes_feeds_and_whitelist(self) -> None:
        d = ResolverDnsbl(device=self.device, feeds=["OISD1", "atf", "oisd1"], whitelist=["Example.COM."])
        d.full_clean()
        self.assertEqual((d.feeds, d.whitelist), (["atf", "oisd1"], ["example.com"]))


# --- REST API ---


class ResolverZoneAPITest(
    _PluginAPI,
    APIViewTestCases.GetObjectViewTestCase,
    APIViewTestCases.ListObjectsViewTestCase,
    APIViewTestCases.CreateObjectViewTestCase,
    APIViewTestCases.UpdateObjectViewTestCase,
    APIViewTestCases.DeleteObjectViewTestCase,
):
    create_data: ClassVar[Any]
    model: type[Model] = ResolverZone
    brief_fields: ClassVar[Any] = ["device", "display", "id", "url", "zone"]
    bulk_update_data: ClassVar[Any] = {"description": "bulk-updated"}

    @classmethod
    def setUpTestData(cls) -> None:
        device = create_test_device("fw1")
        zones = [make_zone(f"z{i}.example.com") for i in range(6)]
        ResolverZone.objects.bulk_create([ResolverZone(device=device, zone=z) for z in zones[:3]])
        cls.create_data = [
            {"device": device.pk, "zone": zones[3].pk},
            {"device": device.pk, "zone": zones[4].pk, "description": "lan"},
            {"device": device.pk, "zone": zones[5].pk},
        ]

    def test_pipeline_contract(self) -> None:
        """The Unbound host-override derivation reads device name -> zone names from this list."""
        self.add_permissions("netbox_system_services.view_resolverzone")
        response = self.client.get(f"{self._get_list_url()}?device=fw1&limit=1000", **self.header)
        rows = {(r["device"]["name"], r["zone"]["name"]) for r in response.json()["results"]}
        self.assertEqual(rows, {("fw1", f"z{i}.example.com") for i in range(3)})

    def test_rejects_duplicate_device_zone(self) -> None:
        existing = ResolverZone.objects.first()
        assert existing is not None
        self.add_permissions("netbox_system_services.add_resolverzone")
        response = self.client.post(
            self._get_list_url(), {"device": existing.device_id, "zone": existing.zone_id}, format="json", **self.header
        )
        self.assertHttpStatus(response, 400)


class ResolverBlocklistAPITest(
    _PluginAPI,
    APIViewTestCases.GetObjectViewTestCase,
    APIViewTestCases.ListObjectsViewTestCase,
    APIViewTestCases.CreateObjectViewTestCase,
    APIViewTestCases.UpdateObjectViewTestCase,
    APIViewTestCases.DeleteObjectViewTestCase,
):
    create_data: ClassVar[Any]
    model: type[Model] = ResolverBlocklist
    brief_fields: ClassVar[Any] = ["device", "display", "id", "name", "url"]
    bulk_update_data: ClassVar[Any] = {"description": "bulk-updated"}

    @classmethod
    def setUpTestData(cls) -> None:
        device = create_test_device("fw1")
        ResolverBlocklist.objects.bulk_create(
            [ResolverBlocklist(device=device, name=f"L{i}", domains=[f"d{i}.example.org"]) for i in range(3)]
        )
        cls.create_data = [
            {"device": device.pk, "name": "TRACKERS", "domains": ["a.example.org", "b.example.org"]},
            {
                "device": device.pk,
                "name": "TELEGRAM",
                "domains": ["t.me"],
                "wildcard": True,
                "source": "core.telegram.org",
            },
            {"device": device.pk, "name": "OTHER", "domains": ["c.example.org"], "description": "x"},
        ]

    def test_pipeline_contract(self) -> None:
        """The Unbound DNSBL derivation reads device name -> (domains, wildcard) from this list."""
        self.add_permissions("netbox_system_services.view_resolverblocklist")
        response = self.client.get(f"{self._get_list_url()}?device=fw1&limit=1000", **self.header)
        rows = {
            (r["device"]["name"], r["name"], tuple(r["domains"]), r["wildcard"]) for r in response.json()["results"]
        }
        self.assertEqual(rows, {("fw1", f"L{i}", (f"d{i}.example.org",), False) for i in range(3)})

    def test_create_dedupes_and_sorts_domains(self) -> None:
        self.add_permissions("netbox_system_services.add_resolverblocklist")
        first = ResolverBlocklist.objects.first()
        assert first is not None
        device = first.device
        data = {"device": device.pk, "name": "DUP", "domains": ["b.example.org", "A.example.org", "b.example.org"]}
        response = self.client.post(self._get_list_url(), data, format="json", **self.header)
        self.assertHttpStatus(response, 201)
        self.assertEqual(ResolverBlocklist.objects.get(name="DUP").domains, ["a.example.org", "b.example.org"])

    def test_rejects_invalid_domain(self) -> None:
        self.add_permissions("netbox_system_services.add_resolverblocklist")
        first = ResolverBlocklist.objects.first()
        assert first is not None
        device = first.device
        response = self.client.post(
            self._get_list_url(),
            {"device": device.pk, "name": "BAD", "domains": ["Not A Domain"]},
            format="json",
            **self.header,
        )
        self.assertHttpStatus(response, 400)
        self.assertFalse(ResolverBlocklist.objects.filter(name="BAD").exists())


class ResolverDnsblAPITest(
    _PluginAPI,
    APIViewTestCases.GetObjectViewTestCase,
    APIViewTestCases.ListObjectsViewTestCase,
    APIViewTestCases.CreateObjectViewTestCase,
    APIViewTestCases.UpdateObjectViewTestCase,
    APIViewTestCases.DeleteObjectViewTestCase,
):
    create_data: ClassVar[Any]
    model: type[Model] = ResolverDnsbl
    brief_fields: ClassVar[Any] = ["device", "display", "enabled", "id", "url"]
    bulk_update_data: ClassVar[Any] = {"nxdomain": True}

    # The generic CRUD tests compare the response with what they sent, so their rows are already normalized
    # (feeds sorted); test_create_normalizes_feeds_and_whitelist covers unsorted input.
    @classmethod
    def setUpTestData(cls) -> None:
        ResolverDnsbl.objects.bulk_create([ResolverDnsbl(device=create_test_device(f"bl-{i}")) for i in range(3)])
        new = [create_test_device(f"bl-new-{i}") for i in range(3)]
        cls.create_data = [
            {"device": new[0].pk, "enabled": True, "feeds": ["ag", "oisd1"]},
            {"device": new[1].pk, "enabled": True, "feeds": ["atf", "oisd1"], "nxdomain": True},
            {"device": new[2].pk, "lists": ["https://lists.example.com/block.txt"], "whitelist": ["example.com"]},
        ]

    def test_pipeline_contract(self) -> None:
        """The router module reads device name -> (enabled, feeds, lists, whitelist, nxdomain)."""
        self.add_permissions("netbox_system_services.view_resolverdnsbl")
        ResolverDnsbl.objects.filter(device__name="bl-0").update(enabled=True, feeds=["atf", "oisd1"], nxdomain=True)
        response = self.client.get(f"{self._get_list_url()}?device=bl-0", **self.header)
        r = response.json()["results"][0]
        self.assertEqual(
            (r["enabled"], r["feeds"], r["lists"], r["whitelist"], r["nxdomain"]),
            (True, ["atf", "oisd1"], [], [], True),
        )

    def test_create_normalizes_feeds_and_whitelist(self) -> None:
        self.add_permissions("netbox_system_services.add_resolverdnsbl")
        data = {
            "device": create_test_device("bl-norm").pk,
            "feeds": ["OISD1", "atf", "oisd1"],
            "whitelist": ["Example.COM."],
        }
        response = self.client.post(self._get_list_url(), data, format="json", **self.header)
        self.assertHttpStatus(response, 201)
        self.assertEqual((response.json()["feeds"], response.json()["whitelist"]), (["atf", "oisd1"], ["example.com"]))


# --- filtersets ---


class ResolverFilterSetTest(TestCase):
    b: Any
    a: Any

    @classmethod
    def setUpTestData(cls) -> None:
        cls.a, cls.b = create_test_device("flt-a"), create_test_device("flt-b")
        za, zb = make_zone("a.example.com"), make_zone("b.example.com")
        ResolverZone.objects.create(device=cls.a, zone=za)
        ResolverZone.objects.create(device=cls.b, zone=zb)
        ResolverBlocklist.objects.create(device=cls.a, name="ADS", domains=["ads.example.org"], wildcard=True)
        ResolverBlocklist.objects.create(device=cls.b, name="TRK", domains=["trk.example.org"])
        ResolverDnsbl.objects.create(device=cls.a, enabled=True)
        ResolverDnsbl.objects.create(device=cls.b, enabled=False, nxdomain=True)

    def _q(self, fs: Any, params: dict[str, Any], model: Any) -> Any:
        return fs(params, model.objects.all()).qs

    def test_zone_by_device_and_zone(self) -> None:
        self.assertEqual(self._q(ResolverZoneFilterSet, {"device": ["flt-a"]}, ResolverZone).count(), 1)
        self.assertEqual(self._q(ResolverZoneFilterSet, {"device_id": [self.b.pk]}, ResolverZone).count(), 1)
        self.assertEqual(self._q(ResolverZoneFilterSet, {"zone": ["b.example.com"]}, ResolverZone).get().device, self.b)

    def test_zone_search(self) -> None:
        self.assertEqual(self._q(ResolverZoneFilterSet, {"q": "a.example"}, ResolverZone).get().device, self.a)

    def test_blocklist_filters(self) -> None:
        self.assertEqual(self._q(ResolverBlocklistFilterSet, {"wildcard": True}, ResolverBlocklist).get().name, "ADS")
        self.assertEqual(
            self._q(ResolverBlocklistFilterSet, {"device": ["flt-b"]}, ResolverBlocklist).get().name, "TRK"
        )
        self.assertEqual(
            self._q(ResolverBlocklistFilterSet, {"q": "trk.example.org"}, ResolverBlocklist).get().name, "TRK"
        )

    def test_dnsbl_filters(self) -> None:
        self.assertEqual(self._q(ResolverDnsblFilterSet, {"enabled": True}, ResolverDnsbl).get().device, self.a)
        self.assertEqual(self._q(ResolverDnsblFilterSet, {"nxdomain": True}, ResolverDnsbl).get().device, self.b)
