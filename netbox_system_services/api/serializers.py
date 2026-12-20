# SPDX-License-Identifier: AGPL-3.0-or-later
from __future__ import annotations

from typing import Any, ClassVar

from dcim.api.serializers import DeviceSerializer, InterfaceSerializer, SiteSerializer
from netbox.api.serializers import NetBoxModelSerializer
from netbox_dns.api.serializers import ZoneSerializer
from rest_framework import serializers

from ..models import (
    DeviceAccessGroup,
    DeviceCLILine,
    DeviceLocalAccount,
    DnsForwardZone,
    DnsHostAlias,
    DnsmasqHost,
    DNSResolverConfig,
    DynamicDNSRecord,
    HostMemoryConfig,
    NTPConfig,
    NTPServer,
    ResolverBlocklist,
    ResolverDnsbl,
    ResolverZone,
    SiteDefaults,
    SNMPCommunity,
    SNMPConfig,
    SNMPTrapTarget,
    SyslogConfig,
    SyslogServer,
    SystemConfig,
    SystemTunable,
    WakeOnLanConfig,
    WakeOnLanTarget,
    normalize_domain,
    normalize_domains,
    normalize_feeds,
    normalize_servers,
)


class SystemConfigSerializer(NetBoxModelSerializer):
    url: serializers.HyperlinkedIdentityField = serializers.HyperlinkedIdentityField(
        view_name="plugins-api:netbox_system_services-api:systemconfig-detail"
    )
    device: DeviceSerializer = DeviceSerializer(nested=True)

    class Meta:
        model = SystemConfig
        fields: ClassVar[tuple[str, ...]] = (
            "id",
            "url",
            "display",
            "device",
            "fqdn",
            "default_gateway",
            "location",
            "contact",
            "ssh_port",
            "ssh_password_auth",
            "ssh_allow_users",
            "ssh_proxy_host",
            "ssh_proxy_port",
            "ssh_proxy_user",
            "ssh_proxy_identity",
            "tags",
            "custom_fields",
            "created",
            "last_updated",
            "ssh_host",
            "ssh_user",
            "ssh_identity",
            "login_banner",
            "manage_interface_baseline",
            "manage_base_lan",
            "manage_lan",
            "manage_timezone",
            "manage_reconcile",
            "manage_plugin_aliases",
            "wan_proto",
            "lan_if",
            "vlan_trunk",
            "vlanif_pfstyle",
            "openwrt_native_dsa",
            "openwrt_network_reload",
            "dhcp_engine",
            "haproxy_setpath_separate_type",
            "config_history_count",
            "allow_unsupported_transceiver",
        )
        brief_fields: ClassVar[tuple[str, ...]] = ("id", "url", "display", "device")


class SNMPConfigSerializer(NetBoxModelSerializer):
    url: serializers.HyperlinkedIdentityField = serializers.HyperlinkedIdentityField(
        view_name="plugins-api:netbox_system_services-api:snmpconfig-detail"
    )
    device: DeviceSerializer = DeviceSerializer(nested=True)

    class Meta:
        model = SNMPConfig
        fields: ClassVar[tuple[str, ...]] = (
            "id",
            "url",
            "display",
            "device",
            "enabled",
            "listen_interface",
            "tags",
            "custom_fields",
            "created",
            "last_updated",
        )
        brief_fields: ClassVar[tuple[str, ...]] = ("id", "url", "display", "device", "enabled")


class SNMPCommunitySerializer(NetBoxModelSerializer):
    url: serializers.HyperlinkedIdentityField = serializers.HyperlinkedIdentityField(
        view_name="plugins-api:netbox_system_services-api:snmpcommunity-detail"
    )
    snmp_config: SNMPConfigSerializer = SNMPConfigSerializer(nested=True)

    class Meta:
        model = SNMPCommunity
        fields: ClassVar[tuple[str, ...]] = (
            "id",
            "url",
            "display",
            "snmp_config",
            "name",
            "access",
            "restricted",
            "tags",
            "custom_fields",
            "created",
            "last_updated",
        )
        brief_fields: ClassVar[tuple[str, ...]] = ("id", "url", "display", "name", "access")


class SNMPTrapTargetSerializer(NetBoxModelSerializer):
    url: serializers.HyperlinkedIdentityField = serializers.HyperlinkedIdentityField(
        view_name="plugins-api:netbox_system_services-api:snmptraptarget-detail"
    )
    snmp_config: SNMPConfigSerializer = SNMPConfigSerializer(nested=True)

    class Meta:
        model = SNMPTrapTarget
        fields: ClassVar[tuple[str, ...]] = (
            "id",
            "url",
            "display",
            "snmp_config",
            "target",
            "port",
            "version",
            "community_ref",
            "tags",
            "custom_fields",
            "created",
            "last_updated",
        )
        brief_fields: ClassVar[tuple[str, ...]] = ("id", "url", "display", "target", "port")


class SyslogConfigSerializer(NetBoxModelSerializer):
    url: serializers.HyperlinkedIdentityField = serializers.HyperlinkedIdentityField(
        view_name="plugins-api:netbox_system_services-api:syslogconfig-detail"
    )
    device: DeviceSerializer = DeviceSerializer(nested=True)

    class Meta:
        model = SyslogConfig
        fields: ClassVar[tuple[str, ...]] = (
            "id",
            "url",
            "display",
            "device",
            "severity",
            "facility",
            "retention_days",
            "filter_string",
            "tags",
            "custom_fields",
            "created",
            "last_updated",
        )
        brief_fields: ClassVar[tuple[str, ...]] = ("id", "url", "display", "device", "severity")


class SyslogServerSerializer(NetBoxModelSerializer):
    url: serializers.HyperlinkedIdentityField = serializers.HyperlinkedIdentityField(
        view_name="plugins-api:netbox_system_services-api:syslogserver-detail"
    )
    syslog_config: SyslogConfigSerializer = SyslogConfigSerializer(nested=True)

    class Meta:
        model = SyslogServer
        fields: ClassVar[tuple[str, ...]] = (
            "id",
            "url",
            "display",
            "syslog_config",
            "host",
            "port",
            "transport",
            "tags",
            "custom_fields",
            "created",
            "last_updated",
        )
        brief_fields: ClassVar[tuple[str, ...]] = ("id", "url", "display", "host", "port")


class NTPConfigSerializer(NetBoxModelSerializer):
    url: serializers.HyperlinkedIdentityField = serializers.HyperlinkedIdentityField(
        view_name="plugins-api:netbox_system_services-api:ntpconfig-detail"
    )
    device: DeviceSerializer = DeviceSerializer(nested=True)

    class Meta:
        model = NTPConfig
        fields: ClassVar[tuple[str, ...]] = (
            "id",
            "url",
            "display",
            "device",
            "enabled",
            "broadcast",
            "serve_lan",
            "tags",
            "custom_fields",
            "created",
            "last_updated",
        )
        brief_fields: ClassVar[tuple[str, ...]] = ("id", "url", "display", "device", "enabled")


class NTPServerSerializer(NetBoxModelSerializer):
    url: serializers.HyperlinkedIdentityField = serializers.HyperlinkedIdentityField(
        view_name="plugins-api:netbox_system_services-api:ntpserver-detail"
    )
    ntp_config: NTPConfigSerializer = NTPConfigSerializer(nested=True)

    class Meta:
        model = NTPServer
        fields: ClassVar[tuple[str, ...]] = (
            "id",
            "url",
            "display",
            "ntp_config",
            "host",
            "prefer",
            "tags",
            "custom_fields",
            "created",
            "last_updated",
        )
        brief_fields: ClassVar[tuple[str, ...]] = ("id", "url", "display", "host", "prefer")


class DNSResolverConfigSerializer(NetBoxModelSerializer):
    url: serializers.HyperlinkedIdentityField = serializers.HyperlinkedIdentityField(
        view_name="plugins-api:netbox_system_services-api:dnsresolverconfig-detail"
    )
    device: DeviceSerializer = DeviceSerializer(nested=True)

    class Meta:
        model = DNSResolverConfig
        fields: ClassVar[tuple[str, ...]] = (
            "id",
            "url",
            "display",
            "device",
            "mode",
            "nameservers",
            "search_domains",
            "tags",
            "custom_fields",
            "created",
            "last_updated",
        )
        brief_fields: ClassVar[tuple[str, ...]] = ("id", "url", "display", "device", "mode")


class DnsForwardZoneSerializer(NetBoxModelSerializer):
    url: serializers.HyperlinkedIdentityField = serializers.HyperlinkedIdentityField(
        view_name="plugins-api:netbox_system_services-api:dnsforwardzone-detail"
    )
    device: DeviceSerializer = DeviceSerializer(nested=True)

    class Meta:
        model = DnsForwardZone
        fields: ClassVar[tuple[str, ...]] = (
            "id",
            "url",
            "display",
            "device",
            "domain",
            "server",
            "port",
            "backend",
            "tcp_upstream",
            "description",
            "tags",
            "custom_fields",
            "created",
            "last_updated",
        )
        brief_fields: ClassVar[tuple[str, ...]] = ("id", "url", "display", "device", "domain", "server")


class SystemTunableSerializer(NetBoxModelSerializer):
    url: serializers.HyperlinkedIdentityField = serializers.HyperlinkedIdentityField(
        view_name="plugins-api:netbox_system_services-api:systemtunable-detail"
    )
    device: DeviceSerializer = DeviceSerializer(nested=True)

    class Meta:
        model = SystemTunable
        fields: ClassVar[tuple[str, ...]] = (
            "id",
            "url",
            "display",
            "device",
            "name",
            "value",
            "description",
            "tags",
            "custom_fields",
            "created",
            "last_updated",
        )
        brief_fields: ClassVar[tuple[str, ...]] = ("id", "url", "display", "device", "name", "value")


class DynamicDNSRecordSerializer(NetBoxModelSerializer):
    url: serializers.HyperlinkedIdentityField = serializers.HyperlinkedIdentityField(
        view_name="plugins-api:netbox_system_services-api:dynamicdnsrecord-detail"
    )
    device: DeviceSerializer = DeviceSerializer(nested=True)

    class Meta:
        model = DynamicDNSRecord
        fields: ClassVar[tuple[str, ...]] = (
            "id",
            "url",
            "display",
            "device",
            "fqdn",
            "zone",
            "service",
            "credential_ref",
            "check_ip_method",
            "enabled",
            "tags",
            "custom_fields",
            "created",
            "last_updated",
        )
        brief_fields: ClassVar[tuple[str, ...]] = ("id", "url", "display", "device", "fqdn", "service")


class HostMemoryConfigSerializer(NetBoxModelSerializer):
    url: serializers.HyperlinkedIdentityField = serializers.HyperlinkedIdentityField(
        view_name="plugins-api:netbox_system_services-api:hostmemoryconfig-detail"
    )
    device: DeviceSerializer = DeviceSerializer(nested=True)

    class Meta:
        model = HostMemoryConfig
        fields: ClassVar[tuple[str, ...]] = (
            "id",
            "url",
            "display",
            "device",
            "swappiness",
            "swap_file_size_mb",
            "zram_percent",
            "zram_size_mb",
            "zram_algorithm",
            "zram_priority",
            "tags",
            "custom_fields",
            "created",
            "last_updated",
        )
        brief_fields: ClassVar[tuple[str, ...]] = ("id", "url", "display", "device")


class WakeOnLanConfigSerializer(NetBoxModelSerializer):
    url: serializers.HyperlinkedIdentityField = serializers.HyperlinkedIdentityField(
        view_name="plugins-api:netbox_system_services-api:wakeonlanconfig-detail"
    )
    device: DeviceSerializer = DeviceSerializer(nested=True)
    interface: InterfaceSerializer = InterfaceSerializer(nested=True, required=False, allow_null=True)

    class Meta:
        model = WakeOnLanConfig
        fields: ClassVar[tuple[str, ...]] = (
            "id",
            "url",
            "display",
            "device",
            "enabled",
            "interface",
            "mode",
            "is_waker",
            "tags",
            "custom_fields",
            "created",
            "last_updated",
        )
        brief_fields: ClassVar[tuple[str, ...]] = ("id", "url", "display", "device", "is_waker")


class WakeOnLanTargetSerializer(NetBoxModelSerializer):
    url: serializers.HyperlinkedIdentityField = serializers.HyperlinkedIdentityField(
        view_name="plugins-api:netbox_system_services-api:wakeonlantarget-detail"
    )
    config: WakeOnLanConfigSerializer = WakeOnLanConfigSerializer(nested=True)
    target_device: DeviceSerializer = DeviceSerializer(nested=True)

    class Meta:
        model = WakeOnLanTarget
        fields: ClassVar[tuple[str, ...]] = (
            "id",
            "url",
            "display",
            "config",
            "target_device",
            "tags",
            "custom_fields",
            "created",
            "last_updated",
        )
        brief_fields: ClassVar[tuple[str, ...]] = ("id", "url", "display", "config", "target_device")


class DnsHostAliasSerializer(NetBoxModelSerializer):
    url: serializers.HyperlinkedIdentityField = serializers.HyperlinkedIdentityField(
        view_name="plugins-api:netbox_system_services-api:dnshostalias-detail"
    )
    device: DeviceSerializer = DeviceSerializer(nested=True)

    class Meta:
        model = DnsHostAlias
        fields: ClassVar[tuple[str, ...]] = (
            "id",
            "url",
            "display",
            "device",
            "hostname",
            "target",
            "description",
            "tags",
            "custom_fields",
            "created",
            "last_updated",
        )
        brief_fields: ClassVar[tuple[str, ...]] = ("id", "url", "display", "device", "hostname", "target")


class DnsmasqHostSerializer(NetBoxModelSerializer):
    url: serializers.HyperlinkedIdentityField = serializers.HyperlinkedIdentityField(
        view_name="plugins-api:netbox_system_services-api:dnsmasqhost-detail"
    )
    device: DeviceSerializer = DeviceSerializer(nested=True)

    class Meta:
        model = DnsmasqHost
        fields: ClassVar[tuple[str, ...]] = (
            "id",
            "url",
            "display",
            "device",
            "hostname",
            "ip_address",
            "description",
            "tags",
            "custom_fields",
            "created",
            "last_updated",
        )
        brief_fields: ClassVar[tuple[str, ...]] = ("id", "url", "display", "device", "hostname", "ip_address")


class DeviceCLILineSerializer(NetBoxModelSerializer):
    url: serializers.HyperlinkedIdentityField = serializers.HyperlinkedIdentityField(
        view_name="plugins-api:netbox_system_services-api:devicecliline-detail"
    )
    device: DeviceSerializer = DeviceSerializer(nested=True)

    class Meta:
        model = DeviceCLILine
        fields: ClassVar[tuple[str, ...]] = (
            "id",
            "url",
            "display",
            "device",
            "line",
            "weight",
            "description",
            "tags",
            "custom_fields",
            "created",
            "last_updated",
        )
        brief_fields: ClassVar[tuple[str, ...]] = ("id", "url", "display", "device", "weight")


class DeviceAccessGroupSerializer(NetBoxModelSerializer):
    url: serializers.HyperlinkedIdentityField = serializers.HyperlinkedIdentityField(
        view_name="plugins-api:netbox_system_services-api:deviceaccessgroup-detail"
    )
    device: DeviceSerializer = DeviceSerializer(nested=True)

    class Meta:
        model = DeviceAccessGroup
        fields: ClassVar[tuple[str, ...]] = (
            "id",
            "url",
            "display",
            "device",
            "name",
            "privileges",
            "description",
            "tags",
            "custom_fields",
            "created",
            "last_updated",
        )
        brief_fields: ClassVar[tuple[str, ...]] = ("id", "url", "display", "device", "name")


class DeviceLocalAccountSerializer(NetBoxModelSerializer):
    url: serializers.HyperlinkedIdentityField = serializers.HyperlinkedIdentityField(
        view_name="plugins-api:netbox_system_services-api:devicelocalaccount-detail"
    )
    device: DeviceSerializer = DeviceSerializer(nested=True)
    group: DeviceAccessGroupSerializer = DeviceAccessGroupSerializer(nested=True)

    class Meta:
        model = DeviceLocalAccount
        fields: ClassVar[tuple[str, ...]] = (
            "id",
            "url",
            "display",
            "device",
            "name",
            "group",
            "enabled",
            "api_key",
            "secret_ref",
            "description",
            "tags",
            "custom_fields",
            "created",
            "last_updated",
        )
        brief_fields: ClassVar[tuple[str, ...]] = ("id", "url", "display", "device", "name")


class ResolverZoneSerializer(NetBoxModelSerializer):
    url: serializers.HyperlinkedIdentityField = serializers.HyperlinkedIdentityField(
        view_name="plugins-api:netbox_system_services-api:resolverzone-detail"
    )
    device: DeviceSerializer = DeviceSerializer(nested=True)
    zone: ZoneSerializer = ZoneSerializer(nested=True)

    class Meta:
        model: type[ResolverZone] = ResolverZone
        fields: ClassVar[tuple[str, ...]] = (
            "id",
            "url",
            "display",
            "device",
            "zone",
            "description",
            "tags",
            "custom_fields",
            "created",
            "last_updated",
        )
        brief_fields: ClassVar[tuple[str, ...]] = ("id", "url", "display", "device", "zone")


class ResolverBlocklistSerializer(NetBoxModelSerializer):
    url: serializers.HyperlinkedIdentityField = serializers.HyperlinkedIdentityField(
        view_name="plugins-api:netbox_system_services-api:resolverblocklist-detail"
    )
    device: DeviceSerializer = DeviceSerializer(nested=True)

    class Meta:
        model = ResolverBlocklist
        fields: ClassVar[tuple[str, ...]] = (
            "id",
            "url",
            "display",
            "device",
            "name",
            "domains",
            "wildcard",
            "source",
            "description",
            "tags",
            "custom_fields",
            "created",
            "last_updated",
        )
        brief_fields: ClassVar[tuple[str, ...]] = ("id", "url", "display", "device", "name")

    def to_internal_value(self, data: Any) -> Any:
        # Normalize before the field validators run, so the API stores what the model's clean_fields would.
        if isinstance(data.get("domains"), list):
            data = {**data, "domains": normalize_domains(data["domains"])}
        return super().to_internal_value(data)


class ResolverDnsblSerializer(NetBoxModelSerializer):
    url: serializers.HyperlinkedIdentityField = serializers.HyperlinkedIdentityField(
        view_name="plugins-api:netbox_system_services-api:resolverdnsbl-detail"
    )
    device: DeviceSerializer = DeviceSerializer(nested=True)

    class Meta:
        model = ResolverDnsbl
        fields: ClassVar[tuple[str, ...]] = (
            "id",
            "url",
            "display",
            "device",
            "enabled",
            "feeds",
            "lists",
            "whitelist",
            "nxdomain",
            "tags",
            "custom_fields",
            "created",
            "last_updated",
        )
        brief_fields: ClassVar[tuple[str, ...]] = ("id", "url", "display", "device", "enabled")

    def to_internal_value(self, data: Any) -> Any:
        # Normalize before the field validators run (see ResolverBlocklistSerializer).
        if isinstance(data.get("feeds"), list):
            data = {**data, "feeds": normalize_feeds(data["feeds"])}
        if isinstance(data.get("whitelist"), list):
            data = {**data, "whitelist": normalize_domains(data["whitelist"])}
        return super().to_internal_value(data)


class SiteDefaultsSerializer(NetBoxModelSerializer):
    url: serializers.HyperlinkedIdentityField = serializers.HyperlinkedIdentityField(
        view_name="plugins-api:netbox_system_services-api:sitedefaults-detail"
    )
    site: SiteSerializer = SiteSerializer(nested=True)

    class Meta:
        model = SiteDefaults
        fields: ClassVar[tuple[str, ...]] = (
            "id",
            "url",
            "display",
            "site",
            "dns_upstream",
            "dns_search_domain",
            "ntp_servers",
            "syslog_host",
            "syslog_port",
            "syslog_transport",
            "snmp_community_name",
            "snmp_contact",
            "snmp_location",
            "snmp_trap_host",
            "snmp_trap_port",
            "login_banner",
            "tags",
            "custom_fields",
            "created",
            "last_updated",
        )
        brief_fields: ClassVar[tuple[str, ...]] = ("id", "url", "display", "site")

    def to_internal_value(self, data: Any) -> Any:
        # Normalize before the field validators run (design rule 11), as SiteDefaults.clean_fields does.
        if isinstance(data.get("dns_search_domain"), str):
            data = {**data, "dns_search_domain": normalize_domain(data["dns_search_domain"])}
        if isinstance(data.get("ntp_servers"), list):
            data = {**data, "ntp_servers": normalize_servers(data["ntp_servers"])}
        return super().to_internal_value(data)
