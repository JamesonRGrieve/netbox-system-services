# SPDX-License-Identifier: AGPL-3.0-or-later
from typing import ClassVar

from dcim.models import Device, Interface, Site
from django import forms
from netbox.forms import NetBoxModelFilterSetForm, NetBoxModelForm
from netbox_dns.models import Zone
from utilities.forms.fields import (
    DynamicModelChoiceField,
    DynamicModelMultipleChoiceField,
    TagFilterField,
)
from utilities.forms.rendering import FieldSet

from .choices import (
    DNSForwardBackendChoices,
    DNSResolverModeChoices,
    SNMPAccessChoices,
    SNMPVersionChoices,
    SyslogFacilityChoices,
    SyslogSeverityChoices,
    SyslogTransportChoices,
    WakeOnLanModeChoices,
    ZramAlgorithmChoices,
)
from .models import (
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
)


class SystemConfigForm(NetBoxModelForm):
    device: DynamicModelChoiceField = DynamicModelChoiceField(queryset=Device.objects.all())

    fieldsets: tuple[FieldSet, ...] = (
        FieldSet("device", "fqdn", "default_gateway", name="System"),
        FieldSet(
            "ssh_port", "ssh_password_auth", "ssh_allow_users", "ssh_host", "ssh_user", "ssh_identity", name="SSH"
        ),
        FieldSet(
            "manage_interface_baseline",
            "manage_base_lan",
            "manage_lan",
            "manage_timezone",
            "manage_reconcile",
            "manage_plugin_aliases",
            name="Managed subsystems",
        ),
        FieldSet(
            "wan_proto",
            "lan_if",
            "vlan_trunk",
            "vlanif_pfstyle",
            "openwrt_native_dsa",
            "openwrt_network_reload",
            "dhcp_engine",
            "haproxy_setpath_separate_type",
            "login_banner",
            name="Platform quirks",
        ),
        FieldSet("location", "contact", name="SNMP identity"),
        FieldSet("config_history_count", name="Configuration history"),
        FieldSet("allow_unsupported_transceiver", name="Transceivers"),
    )

    class Meta:
        model = SystemConfig
        fields: ClassVar[tuple[str, ...]] = (
            "device",
            "fqdn",
            "default_gateway",
            "ssh_port",
            "ssh_password_auth",
            "ssh_allow_users",
            "location",
            "contact",
            "tags",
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


class SNMPConfigForm(NetBoxModelForm):
    device: DynamicModelChoiceField = DynamicModelChoiceField(queryset=Device.objects.all())

    fieldsets: tuple[FieldSet, ...] = (FieldSet("device", "enabled", "listen_interface", name="SNMP agent"),)

    class Meta:
        model = SNMPConfig
        fields: ClassVar[tuple[str, ...]] = ("device", "enabled", "listen_interface", "tags")


class SNMPCommunityForm(NetBoxModelForm):
    snmp_config: DynamicModelChoiceField = DynamicModelChoiceField(queryset=SNMPConfig.objects.all())

    fieldsets: tuple[FieldSet, ...] = (FieldSet("snmp_config", "name", "access", "restricted", name="Community"),)

    class Meta:
        model = SNMPCommunity
        fields: ClassVar[tuple[str, ...]] = ("snmp_config", "name", "access", "restricted", "tags")


class SNMPTrapTargetForm(NetBoxModelForm):
    snmp_config: DynamicModelChoiceField = DynamicModelChoiceField(queryset=SNMPConfig.objects.all())

    fieldsets: tuple[FieldSet, ...] = (
        FieldSet("snmp_config", "target", "port", "version", "community_ref", name="Trap target"),
    )

    class Meta:
        model = SNMPTrapTarget
        fields: ClassVar[tuple[str, ...]] = ("snmp_config", "target", "port", "version", "community_ref", "tags")


class SyslogConfigForm(NetBoxModelForm):
    device: DynamicModelChoiceField = DynamicModelChoiceField(queryset=Device.objects.all())

    fieldsets: tuple[FieldSet, ...] = (
        FieldSet("device", "severity", "facility", "retention_days", name="Syslog policy"),
        FieldSet("filter_string", name="Filter"),
    )

    class Meta:
        model = SyslogConfig
        fields: ClassVar[tuple[str, ...]] = (
            "device",
            "severity",
            "facility",
            "retention_days",
            "filter_string",
            "tags",
        )


class SyslogServerForm(NetBoxModelForm):
    syslog_config: DynamicModelChoiceField = DynamicModelChoiceField(queryset=SyslogConfig.objects.all())

    fieldsets: tuple[FieldSet, ...] = (FieldSet("syslog_config", "host", "port", "transport", name="Server"),)

    class Meta:
        model = SyslogServer
        fields: ClassVar[tuple[str, ...]] = ("syslog_config", "host", "port", "transport", "tags")


class NTPConfigForm(NetBoxModelForm):
    device: DynamicModelChoiceField = DynamicModelChoiceField(queryset=Device.objects.all())

    fieldsets: tuple[FieldSet, ...] = (FieldSet("device", "enabled", "broadcast", "serve_lan", name="NTP roles"),)

    class Meta:
        model = NTPConfig
        fields: ClassVar[tuple[str, ...]] = ("device", "enabled", "broadcast", "serve_lan", "tags")


class NTPServerForm(NetBoxModelForm):
    ntp_config: DynamicModelChoiceField = DynamicModelChoiceField(queryset=NTPConfig.objects.all())

    fieldsets: tuple[FieldSet, ...] = (FieldSet("ntp_config", "host", "prefer", name="Server"),)

    class Meta:
        model = NTPServer
        fields: ClassVar[tuple[str, ...]] = ("ntp_config", "host", "prefer", "tags")


class DNSResolverConfigForm(NetBoxModelForm):
    device: DynamicModelChoiceField = DynamicModelChoiceField(queryset=Device.objects.all())

    fieldsets: tuple[FieldSet, ...] = (FieldSet("device", "mode", "nameservers", "search_domains", name="Resolver"),)

    class Meta:
        model = DNSResolverConfig
        fields: ClassVar[tuple[str, ...]] = ("device", "mode", "nameservers", "search_domains", "tags")


class DnsForwardZoneForm(NetBoxModelForm):
    device: DynamicModelChoiceField = DynamicModelChoiceField(queryset=Device.objects.all())

    fieldsets: tuple[FieldSet, ...] = (
        FieldSet("device", "domain", "server", "port", "backend", "tcp_upstream", "description", name="Forward zone"),
    )

    class Meta:
        model = DnsForwardZone
        fields: ClassVar[tuple[str, ...]] = (
            "device",
            "domain",
            "server",
            "port",
            "backend",
            "tcp_upstream",
            "description",
            "tags",
        )


class SystemTunableForm(NetBoxModelForm):
    device: DynamicModelChoiceField = DynamicModelChoiceField(queryset=Device.objects.all())

    fieldsets: tuple[FieldSet, ...] = (FieldSet("device", "name", "value", "description", name="Tunable"),)

    class Meta:
        model = SystemTunable
        fields: ClassVar[tuple[str, ...]] = ("device", "name", "value", "description", "tags")


class DynamicDNSRecordForm(NetBoxModelForm):
    device: DynamicModelChoiceField = DynamicModelChoiceField(queryset=Device.objects.all())

    fieldsets: tuple[FieldSet, ...] = (
        FieldSet(
            "device", "fqdn", "zone", "service", "credential_ref", "check_ip_method", "enabled", name="Dynamic DNS"
        ),
    )

    class Meta:
        model = DynamicDNSRecord
        fields: ClassVar[tuple[str, ...]] = (
            "device",
            "fqdn",
            "zone",
            "service",
            "credential_ref",
            "check_ip_method",
            "enabled",
            "tags",
        )


class HostMemoryConfigForm(NetBoxModelForm):
    device: DynamicModelChoiceField = DynamicModelChoiceField(queryset=Device.objects.all())

    fieldsets: tuple[FieldSet, ...] = (
        FieldSet("device", "swappiness", "swap_file_size_mb", name="Memory"),
        FieldSet("zram_percent", "zram_size_mb", "zram_algorithm", "zram_priority", name="zram"),
    )

    class Meta:
        model = HostMemoryConfig
        fields: ClassVar[tuple[str, ...]] = (
            "device",
            "swappiness",
            "swap_file_size_mb",
            "zram_percent",
            "zram_size_mb",
            "zram_algorithm",
            "zram_priority",
            "tags",
        )


class WakeOnLanConfigForm(NetBoxModelForm):
    device: DynamicModelChoiceField = DynamicModelChoiceField(queryset=Device.objects.all())
    interface: DynamicModelChoiceField = DynamicModelChoiceField(
        queryset=Interface.objects.all(),
        required=False,
        query_params={"device_id": "$device"},
    )

    fieldsets: tuple[FieldSet, ...] = (
        FieldSet("device", "enabled", "interface", "mode", "is_waker", name="Wake-on-LAN"),
    )

    class Meta:
        model = WakeOnLanConfig
        fields: ClassVar[tuple[str, ...]] = ("device", "enabled", "interface", "mode", "is_waker", "tags")


class WakeOnLanTargetForm(NetBoxModelForm):
    config: DynamicModelChoiceField = DynamicModelChoiceField(queryset=WakeOnLanConfig.objects.all())
    target_device: DynamicModelChoiceField = DynamicModelChoiceField(queryset=Device.objects.all())

    fieldsets: tuple[FieldSet, ...] = (FieldSet("config", "target_device", name="Wake-on-LAN Target"),)

    class Meta:
        model = WakeOnLanTarget
        fields: ClassVar[tuple[str, ...]] = ("config", "target_device", "tags")


class SystemConfigFilterForm(NetBoxModelFilterSetForm):
    model = SystemConfig
    device_id: DynamicModelMultipleChoiceField = DynamicModelMultipleChoiceField(
        queryset=Device.objects.all(), required=False, label="Device"
    )
    tag: TagFilterField = TagFilterField(SystemConfig)


class SNMPConfigFilterForm(NetBoxModelFilterSetForm):
    model = SNMPConfig
    device_id: DynamicModelMultipleChoiceField = DynamicModelMultipleChoiceField(
        queryset=Device.objects.all(), required=False, label="Device"
    )
    enabled: forms.NullBooleanField = forms.NullBooleanField(required=False)
    tag: TagFilterField = TagFilterField(SNMPConfig)


class SNMPCommunityFilterForm(NetBoxModelFilterSetForm):
    model = SNMPCommunity
    snmp_config_id: DynamicModelMultipleChoiceField = DynamicModelMultipleChoiceField(
        queryset=SNMPConfig.objects.all(), required=False, label="SNMP Config"
    )
    access: forms.MultipleChoiceField = forms.MultipleChoiceField(choices=SNMPAccessChoices, required=False)
    restricted: forms.NullBooleanField = forms.NullBooleanField(required=False)
    tag: TagFilterField = TagFilterField(SNMPCommunity)


class SNMPTrapTargetFilterForm(NetBoxModelFilterSetForm):
    model = SNMPTrapTarget
    snmp_config_id: DynamicModelMultipleChoiceField = DynamicModelMultipleChoiceField(
        queryset=SNMPConfig.objects.all(), required=False, label="SNMP Config"
    )
    version: forms.MultipleChoiceField = forms.MultipleChoiceField(choices=SNMPVersionChoices, required=False)
    tag: TagFilterField = TagFilterField(SNMPTrapTarget)


class SyslogConfigFilterForm(NetBoxModelFilterSetForm):
    model = SyslogConfig
    device_id: DynamicModelMultipleChoiceField = DynamicModelMultipleChoiceField(
        queryset=Device.objects.all(), required=False, label="Device"
    )
    severity: forms.MultipleChoiceField = forms.MultipleChoiceField(choices=SyslogSeverityChoices, required=False)
    facility: forms.MultipleChoiceField = forms.MultipleChoiceField(choices=SyslogFacilityChoices, required=False)
    tag: TagFilterField = TagFilterField(SyslogConfig)


class SyslogServerFilterForm(NetBoxModelFilterSetForm):
    model = SyslogServer
    syslog_config_id: DynamicModelMultipleChoiceField = DynamicModelMultipleChoiceField(
        queryset=SyslogConfig.objects.all(), required=False, label="Syslog Config"
    )
    transport: forms.MultipleChoiceField = forms.MultipleChoiceField(choices=SyslogTransportChoices, required=False)
    tag: TagFilterField = TagFilterField(SyslogServer)


class NTPConfigFilterForm(NetBoxModelFilterSetForm):
    model = NTPConfig
    device_id: DynamicModelMultipleChoiceField = DynamicModelMultipleChoiceField(
        queryset=Device.objects.all(), required=False, label="Device"
    )
    enabled: forms.NullBooleanField = forms.NullBooleanField(required=False)
    broadcast: forms.NullBooleanField = forms.NullBooleanField(required=False)
    serve_lan: forms.NullBooleanField = forms.NullBooleanField(required=False)
    tag: TagFilterField = TagFilterField(NTPConfig)


class NTPServerFilterForm(NetBoxModelFilterSetForm):
    model = NTPServer
    ntp_config_id: DynamicModelMultipleChoiceField = DynamicModelMultipleChoiceField(
        queryset=NTPConfig.objects.all(), required=False, label="NTP Config"
    )
    prefer: forms.NullBooleanField = forms.NullBooleanField(required=False)
    tag: TagFilterField = TagFilterField(NTPServer)


class DNSResolverConfigFilterForm(NetBoxModelFilterSetForm):
    model = DNSResolverConfig
    device_id: DynamicModelMultipleChoiceField = DynamicModelMultipleChoiceField(
        queryset=Device.objects.all(), required=False, label="Device"
    )
    mode: forms.MultipleChoiceField = forms.MultipleChoiceField(choices=DNSResolverModeChoices, required=False)
    tag: TagFilterField = TagFilterField(DNSResolverConfig)


class DnsForwardZoneFilterForm(NetBoxModelFilterSetForm):
    model = DnsForwardZone
    device_id: DynamicModelMultipleChoiceField = DynamicModelMultipleChoiceField(
        queryset=Device.objects.all(), required=False, label="Device"
    )
    backend: forms.MultipleChoiceField = forms.MultipleChoiceField(choices=DNSForwardBackendChoices, required=False)
    tcp_upstream: forms.NullBooleanField = forms.NullBooleanField(required=False)
    tag: TagFilterField = TagFilterField(DnsForwardZone)


class SystemTunableFilterForm(NetBoxModelFilterSetForm):
    model = SystemTunable
    device_id: DynamicModelMultipleChoiceField = DynamicModelMultipleChoiceField(
        queryset=Device.objects.all(), required=False, label="Device"
    )
    tag: TagFilterField = TagFilterField(SystemTunable)


class DynamicDNSRecordFilterForm(NetBoxModelFilterSetForm):
    model = DynamicDNSRecord
    device_id: DynamicModelMultipleChoiceField = DynamicModelMultipleChoiceField(
        queryset=Device.objects.all(), required=False, label="Device"
    )
    enabled: forms.NullBooleanField = forms.NullBooleanField(required=False)
    tag: TagFilterField = TagFilterField(DynamicDNSRecord)


class HostMemoryConfigFilterForm(NetBoxModelFilterSetForm):
    model = HostMemoryConfig
    device_id: DynamicModelMultipleChoiceField = DynamicModelMultipleChoiceField(
        queryset=Device.objects.all(), required=False, label="Device"
    )
    zram_algorithm: forms.MultipleChoiceField = forms.MultipleChoiceField(choices=ZramAlgorithmChoices, required=False)
    tag: TagFilterField = TagFilterField(HostMemoryConfig)


class WakeOnLanConfigFilterForm(NetBoxModelFilterSetForm):
    model = WakeOnLanConfig
    device_id: DynamicModelMultipleChoiceField = DynamicModelMultipleChoiceField(
        queryset=Device.objects.all(), required=False, label="Device"
    )
    mode: forms.MultipleChoiceField = forms.MultipleChoiceField(choices=WakeOnLanModeChoices, required=False)
    enabled: forms.NullBooleanField = forms.NullBooleanField(required=False)
    is_waker: forms.NullBooleanField = forms.NullBooleanField(required=False)
    tag: TagFilterField = TagFilterField(WakeOnLanConfig)


class WakeOnLanTargetFilterForm(NetBoxModelFilterSetForm):
    model = WakeOnLanTarget
    config_id: DynamicModelMultipleChoiceField = DynamicModelMultipleChoiceField(
        queryset=WakeOnLanConfig.objects.all(), required=False, label="WoL Config"
    )
    target_device_id: DynamicModelMultipleChoiceField = DynamicModelMultipleChoiceField(
        queryset=Device.objects.all(), required=False, label="Target Device"
    )
    tag: TagFilterField = TagFilterField(WakeOnLanTarget)


class DeviceAccessGroupForm(NetBoxModelForm):
    device: DynamicModelChoiceField = DynamicModelChoiceField(queryset=Device.objects.all())

    fieldsets: tuple[FieldSet, ...] = (FieldSet("device", "name", "privileges", "description", name="Access Group"),)

    class Meta:
        model = DeviceAccessGroup
        fields: ClassVar[tuple[str, ...]] = ("device", "name", "privileges", "description", "tags")


class DeviceLocalAccountForm(NetBoxModelForm):
    device: DynamicModelChoiceField = DynamicModelChoiceField(queryset=Device.objects.all())
    group: DynamicModelChoiceField = DynamicModelChoiceField(
        queryset=DeviceAccessGroup.objects.all(), query_params={"device_id": "$device"}
    )

    fieldsets: tuple[FieldSet, ...] = (
        FieldSet("device", "name", "group", "enabled", name="Account"),
        FieldSet("api_key", "secret_ref", name="API key"),
        FieldSet("description", name="Notes"),
    )

    class Meta:
        model = DeviceLocalAccount
        fields: ClassVar[tuple[str, ...]] = (
            "device",
            "name",
            "group",
            "enabled",
            "api_key",
            "secret_ref",
            "description",
            "tags",
        )


class DeviceAccessGroupFilterForm(NetBoxModelFilterSetForm):
    model = DeviceAccessGroup
    device_id: DynamicModelMultipleChoiceField = DynamicModelMultipleChoiceField(
        queryset=Device.objects.all(), required=False, label="Device"
    )
    tag: TagFilterField = TagFilterField(DeviceAccessGroup)


class DeviceLocalAccountFilterForm(NetBoxModelFilterSetForm):
    model = DeviceLocalAccount
    device_id: DynamicModelMultipleChoiceField = DynamicModelMultipleChoiceField(
        queryset=Device.objects.all(), required=False, label="Device"
    )
    group_id: DynamicModelMultipleChoiceField = DynamicModelMultipleChoiceField(
        queryset=DeviceAccessGroup.objects.all(), required=False, label="Group"
    )
    enabled: forms.NullBooleanField = forms.NullBooleanField(required=False)
    api_key: forms.NullBooleanField = forms.NullBooleanField(required=False)
    tag: TagFilterField = TagFilterField(DeviceLocalAccount)


class ResolverZoneForm(NetBoxModelForm):
    device: DynamicModelChoiceField = DynamicModelChoiceField(queryset=Device.objects.all())
    zone: DynamicModelChoiceField = DynamicModelChoiceField(queryset=Zone.objects.all())

    fieldsets: tuple[FieldSet, ...] = (FieldSet("device", "zone", "description", name="Resolver zone"),)

    class Meta:
        model: type[ResolverZone] = ResolverZone
        fields: ClassVar[tuple[str, ...]] = ("device", "zone", "description", "tags")


class ResolverBlocklistForm(NetBoxModelForm):
    device: DynamicModelChoiceField = DynamicModelChoiceField(queryset=Device.objects.all())

    fieldsets: tuple[FieldSet, ...] = (
        FieldSet("device", "name", "domains", "wildcard", "source", "description", name="Resolver blocklist"),
    )

    class Meta:
        model = ResolverBlocklist
        fields: ClassVar[tuple[str, ...]] = ("device", "name", "domains", "wildcard", "source", "description", "tags")


class ResolverDnsblForm(NetBoxModelForm):
    device: DynamicModelChoiceField = DynamicModelChoiceField(queryset=Device.objects.all())

    fieldsets: tuple[FieldSet, ...] = (
        FieldSet("device", "enabled", "feeds", "lists", "whitelist", "nxdomain", name="Resolver DNSBL"),
    )

    class Meta:
        model = ResolverDnsbl
        fields: ClassVar[tuple[str, ...]] = ("device", "enabled", "feeds", "lists", "whitelist", "nxdomain", "tags")


class ResolverZoneFilterForm(NetBoxModelFilterSetForm):
    model = ResolverZone
    device_id: DynamicModelMultipleChoiceField = DynamicModelMultipleChoiceField(
        queryset=Device.objects.all(), required=False, label="Device"
    )
    zone_id: DynamicModelMultipleChoiceField = DynamicModelMultipleChoiceField(
        queryset=Zone.objects.all(), required=False, label="Zone"
    )
    tag: TagFilterField = TagFilterField(ResolverZone)


class ResolverBlocklistFilterForm(NetBoxModelFilterSetForm):
    model = ResolverBlocklist
    device_id: DynamicModelMultipleChoiceField = DynamicModelMultipleChoiceField(
        queryset=Device.objects.all(), required=False, label="Device"
    )
    wildcard: forms.NullBooleanField = forms.NullBooleanField(required=False)
    tag: TagFilterField = TagFilterField(ResolverBlocklist)


class ResolverDnsblFilterForm(NetBoxModelFilterSetForm):
    model = ResolverDnsbl
    device_id: DynamicModelMultipleChoiceField = DynamicModelMultipleChoiceField(
        queryset=Device.objects.all(), required=False, label="Device"
    )
    enabled: forms.NullBooleanField = forms.NullBooleanField(required=False)
    nxdomain: forms.NullBooleanField = forms.NullBooleanField(required=False)
    tag: TagFilterField = TagFilterField(ResolverDnsbl)


class SiteDefaultsForm(NetBoxModelForm):
    site: DynamicModelChoiceField = DynamicModelChoiceField(queryset=Site.objects.all())

    fieldsets: tuple[FieldSet, ...] = (
        FieldSet("site", name="Site"),
        FieldSet("dns_upstream", "dns_search_domain", "ntp_servers", name="DNS and NTP"),
        FieldSet("syslog_host", "syslog_port", "syslog_transport", name="Syslog"),
        FieldSet(
            "snmp_community_name", "snmp_contact", "snmp_location", "snmp_trap_host", "snmp_trap_port", name="SNMP"
        ),
        FieldSet("login_banner", name="Banner"),
    )

    class Meta:
        model = SiteDefaults
        fields: ClassVar[tuple[str, ...]] = (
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
        )


class SiteDefaultsFilterForm(NetBoxModelFilterSetForm):
    model = SiteDefaults
    site_id: DynamicModelMultipleChoiceField = DynamicModelMultipleChoiceField(
        queryset=Site.objects.all(), required=False, label="Site"
    )
    tag: TagFilterField = TagFilterField(SiteDefaults)


class DnsHostAliasForm(NetBoxModelForm):
    device: DynamicModelChoiceField = DynamicModelChoiceField(queryset=Device.objects.all())

    fieldsets: tuple[FieldSet, ...] = (FieldSet("device", "hostname", "target", "description", name="DNS host alias"),)

    class Meta:
        model = DnsHostAlias
        fields: ClassVar[tuple[str, ...]] = ("device", "hostname", "target", "description", "tags")


class DnsHostAliasFilterForm(NetBoxModelFilterSetForm):
    model = DnsHostAlias
    device_id: DynamicModelMultipleChoiceField = DynamicModelMultipleChoiceField(
        queryset=Device.objects.all(), required=False, label="Device"
    )
    tag: TagFilterField = TagFilterField(DnsHostAlias)


class DnsmasqHostForm(NetBoxModelForm):
    device: DynamicModelChoiceField = DynamicModelChoiceField(queryset=Device.objects.all())

    fieldsets: tuple[FieldSet, ...] = (
        FieldSet("device", "hostname", "ip_address", "description", name="Dnsmasq host"),
    )

    class Meta:
        model = DnsmasqHost
        fields: ClassVar[tuple[str, ...]] = ("device", "hostname", "ip_address", "description", "tags")


class DnsmasqHostFilterForm(NetBoxModelFilterSetForm):
    model = DnsmasqHost
    device_id: DynamicModelMultipleChoiceField = DynamicModelMultipleChoiceField(
        queryset=Device.objects.all(), required=False, label="Device"
    )
    tag: TagFilterField = TagFilterField(DnsmasqHost)


class DeviceCLILineForm(NetBoxModelForm):
    device: DynamicModelChoiceField = DynamicModelChoiceField(queryset=Device.objects.all())

    fieldsets: tuple[FieldSet, ...] = (FieldSet("device", "line", "weight", "description", name="CLI line"),)

    class Meta:
        model = DeviceCLILine
        fields: ClassVar[tuple[str, ...]] = ("device", "line", "weight", "description", "tags")


class DeviceCLILineFilterForm(NetBoxModelFilterSetForm):
    model = DeviceCLILine
    device_id: DynamicModelMultipleChoiceField = DynamicModelMultipleChoiceField(
        queryset=Device.objects.all(), required=False, label="Device"
    )
    tag: TagFilterField = TagFilterField(DeviceCLILine)
