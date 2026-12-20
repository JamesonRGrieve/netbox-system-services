# SPDX-License-Identifier: AGPL-3.0-or-later
"""The ``q`` search of each FilterSet, and the detail URLs of the models that had none under test, against a real
DB (no mocks). Each search must return the one row whose device (or own text field) matches."""

from typing import Any

from dcim.models import Site
from django.test import TestCase
from netbox_services.orm import all_of, manager
from utilities.testing import create_test_device

from netbox_system_services.filtersets import (
    DeviceAccessGroupFilterSet,
    DeviceCLILineFilterSet,
    DeviceLocalAccountFilterSet,
    DnsHostAliasFilterSet,
    DnsmasqHostFilterSet,
    DNSResolverConfigFilterSet,
    NTPConfigFilterSet,
    ResolverDnsblFilterSet,
    SNMPConfigFilterSet,
    SNMPTrapTargetFilterSet,
    SyslogConfigFilterSet,
)
from netbox_system_services.models import (
    DeviceAccessGroup,
    DeviceCLILine,
    DeviceLocalAccount,
    DnsHostAlias,
    DnsmasqHost,
    DNSResolverConfig,
    NTPConfig,
    ResolverBlocklist,
    ResolverDnsbl,
    SiteDefaults,
    SNMPConfig,
    SNMPTrapTarget,
    SyslogConfig,
)


class SearchTest(TestCase):
    a: Any
    b: Any

    @classmethod
    def setUpTestData(cls) -> None:
        cls.a = create_test_device("srch-a")
        cls.b = create_test_device("srch-b")

    def assert_single(self, filterset: Any, model: type, term: str, device: Any) -> None:
        found: Any = filterset({"q": term}, all_of(model)).qs
        self.assertEqual(found.count(), 1, term)
        self.assertEqual(found.get().device, device)

    def test_snmp_config_by_device_and_interface(self) -> None:
        manager(SNMPConfig).create(device=self.a, listen_interface="lan")
        manager(SNMPConfig).create(device=self.b, listen_interface="wan0")
        self.assert_single(SNMPConfigFilterSet, SNMPConfig, "srch-a", self.a)
        self.assert_single(SNMPConfigFilterSet, SNMPConfig, "wan0", self.b)

    def test_snmp_trap_target_by_target_and_community_ref(self) -> None:
        cfg_a = manager(SNMPConfig).create(device=self.a)
        cfg_b = manager(SNMPConfig).create(device=self.b)
        t1 = manager(SNMPTrapTarget).create(snmp_config=cfg_a, target="192.0.2.50", community_ref="kv/trap-a")
        t2 = manager(SNMPTrapTarget).create(snmp_config=cfg_b, target="192.0.2.51", community_ref="kv/trap-b")
        by_target: Any = SNMPTrapTargetFilterSet({"q": "192.0.2.50"}, all_of(SNMPTrapTarget)).qs
        by_ref: Any = SNMPTrapTargetFilterSet({"q": "trap-b"}, all_of(SNMPTrapTarget)).qs
        self.assertEqual(list(by_target), [t1])
        self.assertEqual(list(by_ref), [t2])

    def test_syslog_config_by_device(self) -> None:
        manager(SyslogConfig).create(device=self.a)
        manager(SyslogConfig).create(device=self.b)
        self.assert_single(SyslogConfigFilterSet, SyslogConfig, "srch-b", self.b)

    def test_ntp_config_by_device(self) -> None:
        manager(NTPConfig).create(device=self.a)
        manager(NTPConfig).create(device=self.b)
        self.assert_single(NTPConfigFilterSet, NTPConfig, "srch-a", self.a)

    def test_dns_resolver_config_by_device(self) -> None:
        manager(DNSResolverConfig).create(device=self.a)
        manager(DNSResolverConfig).create(device=self.b)
        self.assert_single(DNSResolverConfigFilterSet, DNSResolverConfig, "srch-b", self.b)

    def test_resolver_dnsbl_by_device(self) -> None:
        manager(ResolverDnsbl).create(device=self.a)
        manager(ResolverDnsbl).create(device=self.b)
        self.assert_single(ResolverDnsblFilterSet, ResolverDnsbl, "srch-a", self.a)

    def test_dns_host_alias_by_hostname_and_device(self) -> None:
        manager(DnsHostAlias).create(device=self.a, hostname="nas.example.com", target="192.0.2.60")
        manager(DnsHostAlias).create(device=self.b, hostname="cam.example.com", target="192.0.2.61")
        self.assert_single(DnsHostAliasFilterSet, DnsHostAlias, "nas.example", self.a)
        self.assert_single(DnsHostAliasFilterSet, DnsHostAlias, "srch-b", self.b)

    def test_dnsmasq_host_by_hostname_and_device(self) -> None:
        manager(DnsmasqHost).create(device=self.a, hostname="printer", ip_address="192.0.2.62")
        manager(DnsmasqHost).create(device=self.b, hostname="scanner", ip_address="192.0.2.63")
        self.assert_single(DnsmasqHostFilterSet, DnsmasqHost, "printer", self.a)
        self.assert_single(DnsmasqHostFilterSet, DnsmasqHost, "srch-b", self.b)

    def test_device_cli_line_by_line_and_device(self) -> None:
        manager(DeviceCLILine).create(device=self.a, line="set system alpha")
        manager(DeviceCLILine).create(device=self.b, line="set system bravo")
        self.assert_single(DeviceCLILineFilterSet, DeviceCLILine, "alpha", self.a)
        self.assert_single(DeviceCLILineFilterSet, DeviceCLILine, "srch-b", self.b)

    def test_device_access_group_by_name_and_device(self) -> None:
        manager(DeviceAccessGroup).create(device=self.a, name="auditors")
        manager(DeviceAccessGroup).create(device=self.b, name="operators")
        self.assert_single(DeviceAccessGroupFilterSet, DeviceAccessGroup, "auditors", self.a)
        self.assert_single(DeviceAccessGroupFilterSet, DeviceAccessGroup, "srch-b", self.b)

    def test_device_local_account_by_name_group_and_device(self) -> None:
        group_a = manager(DeviceAccessGroup).create(device=self.a, name="grp-a")
        group_b = manager(DeviceAccessGroup).create(device=self.b, name="grp-b")
        manager(DeviceLocalAccount).create(device=self.a, name="alice", group=group_a)
        manager(DeviceLocalAccount).create(device=self.b, name="bob", group=group_b)
        self.assert_single(DeviceLocalAccountFilterSet, DeviceLocalAccount, "alice", self.a)
        self.assert_single(DeviceLocalAccountFilterSet, DeviceLocalAccount, "grp-b", self.b)
        self.assert_single(DeviceLocalAccountFilterSet, DeviceLocalAccount, "srch-a", self.a)


class DetailUrlTest(TestCase):
    def test_resolver_blocklist_str_and_url(self) -> None:
        device = create_test_device("url-fw")
        row = manager(ResolverBlocklist).create(device=device, name="ADS", domains=["ads.example.org"])
        self.assertEqual(str(row), f"{device}: ADS")
        self.assertIn("/plugins/system-services/resolver-blocklists/", row.get_absolute_url())

    def test_resolver_dnsbl_str_and_url(self) -> None:
        device = create_test_device("url-dnsbl")
        row = manager(ResolverDnsbl).create(device=device)
        self.assertEqual(str(row), f"{device}: DNSBL")
        self.assertIn("/plugins/system-services/resolver-dnsbl/", row.get_absolute_url())

    def test_site_defaults_str_and_url(self) -> None:
        site = manager(Site).create(name="UrlSite", slug="urlsite")
        row = manager(SiteDefaults).create(site=site)
        self.assertEqual(str(row), f"{site}: defaults")
        self.assertIn("/plugins/system-services/site-defaults/", row.get_absolute_url())
