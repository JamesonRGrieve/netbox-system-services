# SPDX-License-Identifier: AGPL-3.0-or-later
"""REST API CRUD tests against a real DB + real API client (no mocks).

Composes the explicit CRUD mixins (not the GraphQL-inclusive APIViewTestCase) since the
plugin ships no GraphQL type yet. The per-device singleton configs (OneToOneField to Device)
need a distinct device per created object, so each create_data row targets a fresh device.
"""

from __future__ import annotations

from typing import Any, ClassVar

from django.db.models import Model
from utilities.testing import APIViewTestCases, create_test_device

from netbox_system_services.models import (
    DnsForwardZone,
    DNSResolverConfig,
    DynamicDNSRecord,
    HostMemoryConfig,
    NTPConfig,
    NTPServer,
    SNMPCommunity,
    SNMPConfig,
    SNMPTrapTarget,
    SyslogConfig,
    SyslogServer,
    SystemConfig,
    SystemTunable,
    WakeOnLanConfig,
    WakeOnLanTarget,
)


class _PluginAPI:
    # Plugin API routes are registered under "plugins-api:<label>-api"; the NetBox test base
    # class reverses "<view_namespace>-api", so the "plugins-api:" prefix must be supplied.
    view_namespace: ClassVar[str] = "plugins-api:netbox_system_services"


class SystemConfigAPITest(
    _PluginAPI,
    APIViewTestCases.GetObjectViewTestCase,
    APIViewTestCases.ListObjectsViewTestCase,
    APIViewTestCases.CreateObjectViewTestCase,
    APIViewTestCases.UpdateObjectViewTestCase,
    APIViewTestCases.DeleteObjectViewTestCase,
):
    create_data: ClassVar[Any]
    model: type[Model] = SystemConfig
    brief_fields: ClassVar[Any] = ["device", "display", "id", "url"]
    bulk_update_data: ClassVar[Any] = {"location": "bulk-room"}

    @classmethod
    def setUpTestData(cls) -> None:
        existing = [create_test_device(f"sys-{i}") for i in range(3)]
        SystemConfig.objects.bulk_create([SystemConfig(device=d, location=f"r{i}") for i, d in enumerate(existing)])
        new = [create_test_device(f"sys-new-{i}") for i in range(3)]
        cls.create_data = [
            {
                "device": new[0].pk,
                "default_gateway": "192.0.2.1",
                "location": "A",
                "contact": "a@x",
                "config_history_count": 500,
                "allow_unsupported_transceiver": True,
            },
            {"device": new[1].pk, "default_gateway": "192.0.2.2"},
            {"device": new[2].pk, "location": "C"},
        ]


class SNMPConfigAPITest(
    _PluginAPI,
    APIViewTestCases.GetObjectViewTestCase,
    APIViewTestCases.ListObjectsViewTestCase,
    APIViewTestCases.CreateObjectViewTestCase,
    APIViewTestCases.UpdateObjectViewTestCase,
    APIViewTestCases.DeleteObjectViewTestCase,
):
    create_data: ClassVar[Any]
    model: type[Model] = SNMPConfig
    brief_fields: ClassVar[Any] = ["device", "display", "enabled", "id", "url"]
    bulk_update_data: ClassVar[Any] = {"listen_interface": "mgmt"}

    @classmethod
    def setUpTestData(cls) -> None:
        existing = [create_test_device(f"snmp-{i}") for i in range(3)]
        SNMPConfig.objects.bulk_create([SNMPConfig(device=d) for d in existing])
        new = [create_test_device(f"snmp-new-{i}") for i in range(3)]
        cls.create_data = [
            {"device": new[0].pk, "enabled": True, "listen_interface": "lan"},
            {"device": new[1].pk, "enabled": False},
            {"device": new[2].pk, "enabled": True, "listen_interface": "wan"},
        ]


class SNMPCommunityAPITest(
    _PluginAPI,
    APIViewTestCases.GetObjectViewTestCase,
    APIViewTestCases.ListObjectsViewTestCase,
    APIViewTestCases.CreateObjectViewTestCase,
    APIViewTestCases.UpdateObjectViewTestCase,
    APIViewTestCases.DeleteObjectViewTestCase,
):
    create_data: ClassVar[Any]
    model: type[Model] = SNMPCommunity
    brief_fields: ClassVar[Any] = ["access", "display", "id", "name", "url"]
    bulk_update_data: ClassVar[Any] = {"restricted": True}

    @classmethod
    def setUpTestData(cls) -> None:
        cfg = SNMPConfig.objects.create(device=create_test_device("snmp-com"))
        SNMPCommunity.objects.bulk_create(
            [
                SNMPCommunity(snmp_config=cfg, name="c1", access="ro"),
                SNMPCommunity(snmp_config=cfg, name="c2", access="rw"),
                SNMPCommunity(snmp_config=cfg, name="c3", access="ro"),
            ]
        )
        cls.create_data = [
            {"snmp_config": cfg.pk, "name": "k1", "access": "ro"},
            {"snmp_config": cfg.pk, "name": "k2", "access": "rw", "restricted": True},
            {"snmp_config": cfg.pk, "name": "k3", "access": "ro"},
        ]


class SNMPTrapTargetAPITest(
    _PluginAPI,
    APIViewTestCases.GetObjectViewTestCase,
    APIViewTestCases.ListObjectsViewTestCase,
    APIViewTestCases.CreateObjectViewTestCase,
    APIViewTestCases.UpdateObjectViewTestCase,
    APIViewTestCases.DeleteObjectViewTestCase,
):
    create_data: ClassVar[Any]
    model: type[Model] = SNMPTrapTarget
    brief_fields: ClassVar[Any] = ["display", "id", "port", "target", "url"]
    bulk_update_data: ClassVar[Any] = {"port": 2162}

    @classmethod
    def setUpTestData(cls) -> None:
        cfg = SNMPConfig.objects.create(device=create_test_device("snmp-trap"))
        SNMPTrapTarget.objects.bulk_create(
            [
                SNMPTrapTarget(snmp_config=cfg, target="192.0.2.10", community_ref="t1"),
                SNMPTrapTarget(snmp_config=cfg, target="192.0.2.11", port=1162, version="v1"),
                SNMPTrapTarget(snmp_config=cfg, target="192.0.2.12"),
            ]
        )
        cls.create_data = [
            {"snmp_config": cfg.pk, "target": "192.0.2.20", "port": 162, "version": "v2c", "community_ref": "k"},
            {"snmp_config": cfg.pk, "target": "192.0.2.21", "version": "v1"},
            {"snmp_config": cfg.pk, "target": "2001:db8::1", "port": 2162},
        ]


class SyslogConfigAPITest(
    _PluginAPI,
    APIViewTestCases.GetObjectViewTestCase,
    APIViewTestCases.ListObjectsViewTestCase,
    APIViewTestCases.CreateObjectViewTestCase,
    APIViewTestCases.UpdateObjectViewTestCase,
    APIViewTestCases.DeleteObjectViewTestCase,
):
    create_data: ClassVar[Any]
    model: type[Model] = SyslogConfig
    brief_fields: ClassVar[Any] = ["device", "display", "id", "severity", "url"]
    bulk_update_data: ClassVar[Any] = {"retention_days": 30}

    @classmethod
    def setUpTestData(cls) -> None:
        existing = [create_test_device(f"slog-{i}") for i in range(3)]
        SyslogConfig.objects.bulk_create([SyslogConfig(device=d) for d in existing])
        new = [create_test_device(f"slog-new-{i}") for i in range(3)]
        cls.create_data = [
            {"device": new[0].pk, "severity": "info", "facility": "local0", "retention_days": 14},
            {"device": new[1].pk, "severity": "error", "facility": "user"},
            {"device": new[2].pk, "severity": "debug", "facility": "local7", "retention_days": 1},
        ]


class SyslogServerAPITest(
    _PluginAPI,
    APIViewTestCases.GetObjectViewTestCase,
    APIViewTestCases.ListObjectsViewTestCase,
    APIViewTestCases.CreateObjectViewTestCase,
    APIViewTestCases.UpdateObjectViewTestCase,
    APIViewTestCases.DeleteObjectViewTestCase,
):
    create_data: ClassVar[Any]
    model: type[Model] = SyslogServer
    brief_fields: ClassVar[Any] = ["display", "host", "id", "port", "url"]
    bulk_update_data: ClassVar[Any] = {"port": 1514}

    @classmethod
    def setUpTestData(cls) -> None:
        cfg = SyslogConfig.objects.create(device=create_test_device("slog-srv"))
        SyslogServer.objects.bulk_create(
            [
                SyslogServer(syslog_config=cfg, host="192.0.2.30"),
                SyslogServer(syslog_config=cfg, host="192.0.2.31", port=6514, transport="tls"),
                SyslogServer(syslog_config=cfg, host="2001:db8::2", transport="tcp"),
            ]
        )
        cls.create_data = [
            {"syslog_config": cfg.pk, "host": "192.0.2.40", "port": 514, "transport": "udp"},
            {"syslog_config": cfg.pk, "host": "192.0.2.41", "transport": "tcp"},
            {"syslog_config": cfg.pk, "host": "2001:db8::3", "port": 6514, "transport": "tls"},
        ]


class NTPConfigAPITest(
    _PluginAPI,
    APIViewTestCases.GetObjectViewTestCase,
    APIViewTestCases.ListObjectsViewTestCase,
    APIViewTestCases.CreateObjectViewTestCase,
    APIViewTestCases.UpdateObjectViewTestCase,
    APIViewTestCases.DeleteObjectViewTestCase,
):
    create_data: ClassVar[Any]
    model: type[Model] = NTPConfig
    brief_fields: ClassVar[Any] = ["device", "display", "enabled", "id", "url"]
    bulk_update_data: ClassVar[Any] = {"serve_lan": True}

    @classmethod
    def setUpTestData(cls) -> None:
        existing = [create_test_device(f"ntp-{i}") for i in range(3)]
        NTPConfig.objects.bulk_create([NTPConfig(device=d) for d in existing])
        new = [create_test_device(f"ntp-new-{i}") for i in range(3)]
        cls.create_data = [
            {"device": new[0].pk, "enabled": True, "broadcast": False, "serve_lan": True},
            {"device": new[1].pk, "enabled": False},
            {"device": new[2].pk, "enabled": True},
        ]


class NTPServerAPITest(
    _PluginAPI,
    APIViewTestCases.GetObjectViewTestCase,
    APIViewTestCases.ListObjectsViewTestCase,
    APIViewTestCases.CreateObjectViewTestCase,
    APIViewTestCases.UpdateObjectViewTestCase,
    APIViewTestCases.DeleteObjectViewTestCase,
):
    create_data: ClassVar[Any]
    model: type[Model] = NTPServer
    brief_fields: ClassVar[Any] = ["display", "host", "id", "prefer", "url"]
    bulk_update_data: ClassVar[Any] = {"prefer": True}

    @classmethod
    def setUpTestData(cls) -> None:
        cfg = NTPConfig.objects.create(device=create_test_device("ntp-srv"), enabled=True)
        NTPServer.objects.bulk_create(
            [
                NTPServer(ntp_config=cfg, host="0.pool.ntp.org"),
                NTPServer(ntp_config=cfg, host="1.pool.ntp.org"),
                NTPServer(ntp_config=cfg, host="192.0.2.123"),
            ]
        )
        cls.create_data = [
            {"ntp_config": cfg.pk, "host": "2.pool.ntp.org", "prefer": False},
            {"ntp_config": cfg.pk, "host": "time.example", "prefer": True},
            {"ntp_config": cfg.pk, "host": "192.0.2.124"},
        ]


class DNSResolverConfigAPITest(
    _PluginAPI,
    APIViewTestCases.GetObjectViewTestCase,
    APIViewTestCases.ListObjectsViewTestCase,
    APIViewTestCases.CreateObjectViewTestCase,
    APIViewTestCases.UpdateObjectViewTestCase,
    APIViewTestCases.DeleteObjectViewTestCase,
):
    create_data: ClassVar[Any]
    model: type[Model] = DNSResolverConfig
    brief_fields: ClassVar[Any] = ["device", "display", "id", "mode", "url"]
    bulk_update_data: ClassVar[Any] = {"mode": "dhcp"}

    @classmethod
    def setUpTestData(cls) -> None:
        existing = [create_test_device(f"dns-{i}") for i in range(3)]
        DNSResolverConfig.objects.bulk_create(
            [DNSResolverConfig(device=d, nameservers=["192.0.2.1"], search_domains=["x.example"]) for d in existing]
        )
        new = [create_test_device(f"dns-new-{i}") for i in range(3)]
        cls.create_data = [
            {
                "device": new[0].pk,
                "mode": "static",
                "nameservers": ["192.0.2.1", "192.0.2.2"],
                "search_domains": ["corp.example", "lab.example"],
            },
            {"device": new[1].pk, "mode": "dhcp", "nameservers": [], "search_domains": []},
            {"device": new[2].pk, "mode": "static", "nameservers": ["2001:db8::1"], "search_domains": ["v6.example"]},
        ]


class DnsForwardZoneAPITest(
    _PluginAPI,
    APIViewTestCases.GetObjectViewTestCase,
    APIViewTestCases.ListObjectsViewTestCase,
    APIViewTestCases.CreateObjectViewTestCase,
    APIViewTestCases.UpdateObjectViewTestCase,
    APIViewTestCases.DeleteObjectViewTestCase,
):
    create_data: ClassVar[Any]
    model: type[Model] = DnsForwardZone
    brief_fields: ClassVar[Any] = ["device", "display", "domain", "id", "server", "url"]
    bulk_update_data: ClassVar[Any] = {"port": 5300}

    @classmethod
    def setUpTestData(cls) -> None:
        dev = create_test_device("fwd")
        DnsForwardZone.objects.bulk_create(
            [
                DnsForwardZone(device=dev, domain="a.example", server="192.0.2.1"),
                DnsForwardZone(device=dev, domain="b.example", server="192.0.2.2", backend="dnsmasq"),
                DnsForwardZone(device=dev, domain="c.example", server="2001:db8::1", port=5353, tcp_upstream=True),
            ]
        )
        cls.create_data = [
            {"device": dev.pk, "domain": "k1.example", "server": "192.0.2.10", "port": 53, "backend": "unbound"},
            {
                "device": dev.pk,
                "domain": "k2.example",
                "server": "192.0.2.11",
                "backend": "dnsmasq",
                "tcp_upstream": True,
            },
            {"device": dev.pk, "domain": "k3.example", "server": "2001:db8::9", "port": 5353},
        ]


class SystemTunableAPITest(
    _PluginAPI,
    APIViewTestCases.GetObjectViewTestCase,
    APIViewTestCases.ListObjectsViewTestCase,
    APIViewTestCases.CreateObjectViewTestCase,
    APIViewTestCases.UpdateObjectViewTestCase,
    APIViewTestCases.DeleteObjectViewTestCase,
):
    create_data: ClassVar[Any]
    model: type[Model] = SystemTunable
    brief_fields: ClassVar[Any] = ["device", "display", "id", "name", "url", "value"]
    bulk_update_data: ClassVar[Any] = {"description": "bulk-note"}

    @classmethod
    def setUpTestData(cls) -> None:
        dev = create_test_device("tunable")
        SystemTunable.objects.bulk_create(
            [
                SystemTunable(device=dev, name="net.inet.ip.forwarding", value="1"),
                SystemTunable(device=dev, name="net.inet6.ip6.forwarding", value="1"),
                SystemTunable(device=dev, name="kern.maxfiles", value="65536"),
            ]
        )
        cls.create_data = [
            {"device": dev.pk, "name": "net.inet.tcp.blackhole", "value": "2"},
            {"device": dev.pk, "name": "net.inet.udp.blackhole", "value": "1", "description": "drop"},
            {"device": dev.pk, "name": "kern.ipc.somaxconn", "value": "1024"},
        ]


class DynamicDNSRecordAPITest(
    _PluginAPI,
    APIViewTestCases.GetObjectViewTestCase,
    APIViewTestCases.ListObjectsViewTestCase,
    APIViewTestCases.CreateObjectViewTestCase,
    APIViewTestCases.UpdateObjectViewTestCase,
    APIViewTestCases.DeleteObjectViewTestCase,
):
    create_data: ClassVar[Any]
    model: type[Model] = DynamicDNSRecord
    brief_fields: ClassVar[Any] = ["device", "display", "fqdn", "id", "service", "url"]
    bulk_update_data: ClassVar[Any] = {"zone": "bulk.example"}

    @classmethod
    def setUpTestData(cls) -> None:
        dev = create_test_device("ddns")
        DynamicDNSRecord.objects.bulk_create(
            [
                DynamicDNSRecord(device=dev, fqdn="a.example", credential_ref="ddns/a"),
                DynamicDNSRecord(device=dev, fqdn="b.example", service="route53", enabled=False),
                DynamicDNSRecord(device=dev, fqdn="c.example", zone="example", check_ip_method="cmd"),
            ]
        )
        cls.create_data = [
            {"device": dev.pk, "fqdn": "k1.example", "service": "cloudflare", "credential_ref": "ddns/k1"},
            {"device": dev.pk, "fqdn": "k2.example", "service": "route53", "zone": "example", "enabled": False},
            {"device": dev.pk, "fqdn": "k3.example", "check_ip_method": "web"},
        ]


class HostMemoryConfigAPITest(
    _PluginAPI,
    APIViewTestCases.GetObjectViewTestCase,
    APIViewTestCases.ListObjectsViewTestCase,
    APIViewTestCases.CreateObjectViewTestCase,
    APIViewTestCases.UpdateObjectViewTestCase,
    APIViewTestCases.DeleteObjectViewTestCase,
):
    create_data: ClassVar[Any]
    model: type[Model] = HostMemoryConfig
    brief_fields: ClassVar[Any] = ["device", "display", "id", "url"]
    bulk_update_data: ClassVar[Any] = {"swappiness": 15}

    @classmethod
    def setUpTestData(cls) -> None:
        existing = [create_test_device(f"hmem-{i}") for i in range(3)]
        HostMemoryConfig.objects.bulk_create(
            [HostMemoryConfig(device=d, swappiness=i * 10) for i, d in enumerate(existing)]
        )
        new = [create_test_device(f"hmem-new-{i}") for i in range(3)]
        cls.create_data = [
            {
                "device": new[0].pk,
                "swappiness": 10,
                "swap_file_size_mb": 2048,
                "zram_percent": 50,
                "zram_algorithm": "zstd",
                "zram_priority": 100,
            },
            {"device": new[1].pk, "swap_file_size_mb": 0},
            {"device": new[2].pk, "zram_size_mb": 4096, "zram_algorithm": "lz4"},
        ]


class WakeOnLanConfigAPITest(
    _PluginAPI,
    APIViewTestCases.GetObjectViewTestCase,
    APIViewTestCases.ListObjectsViewTestCase,
    APIViewTestCases.CreateObjectViewTestCase,
    APIViewTestCases.UpdateObjectViewTestCase,
    APIViewTestCases.DeleteObjectViewTestCase,
):
    create_data: ClassVar[Any]
    model: type[Model] = WakeOnLanConfig
    brief_fields: ClassVar[Any] = ["device", "display", "id", "is_waker", "url"]
    bulk_update_data: ClassVar[Any] = {"is_waker": True}

    @classmethod
    def setUpTestData(cls) -> None:
        existing = [create_test_device(f"wol-{i}") for i in range(3)]
        WakeOnLanConfig.objects.bulk_create([WakeOnLanConfig(device=d) for d in existing])
        new = [create_test_device(f"wol-new-{i}") for i in range(3)]
        cls.create_data = [
            {"device": new[0].pk, "enabled": True, "mode": "g", "is_waker": True},
            {"device": new[1].pk, "enabled": False},
            {"device": new[2].pk, "mode": "b", "is_waker": True},
        ]


class WakeOnLanTargetAPITest(
    _PluginAPI,
    APIViewTestCases.GetObjectViewTestCase,
    APIViewTestCases.ListObjectsViewTestCase,
    APIViewTestCases.CreateObjectViewTestCase,
    APIViewTestCases.UpdateObjectViewTestCase,
    APIViewTestCases.DeleteObjectViewTestCase,
):
    create_data: ClassVar[Any]
    model: type[Model] = WakeOnLanTarget
    brief_fields: ClassVar[Any] = ["config", "display", "id", "target_device", "url"]

    @classmethod
    def setUpTestData(cls) -> None:
        cfg = WakeOnLanConfig.objects.create(device=create_test_device("wol-waker"), is_waker=True)
        seed = [create_test_device(f"wol-seed-{i}") for i in range(3)]
        WakeOnLanTarget.objects.bulk_create([WakeOnLanTarget(config=cfg, target_device=d) for d in seed])
        new = [create_test_device(f"wol-tgt-{i}") for i in range(3)]
        cls.create_data = [
            {"config": cfg.pk, "target_device": new[0].pk},
            {"config": cfg.pk, "target_device": new[1].pk},
            {"config": cfg.pk, "target_device": new[2].pk},
        ]
