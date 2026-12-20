# SPDX-License-Identifier: AGPL-3.0-or-later
import django_tables2 as tables
from netbox.tables import NetBoxTable, columns

from .models import (
    DeviceAccessGroup,
    DeviceLocalAccount,
    DnsForwardZone,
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

# An empty list shows the table's dash, like a missing value.
NO_ITEMS = (None, "", list[str]())


class SystemConfigTable(NetBoxTable):
    device: tables.Column = tables.Column(linkify=True)
    tags: columns.TagColumn = columns.TagColumn(url_name="plugins:netbox_system_services:systemconfig_list")

    class Meta(NetBoxTable.Meta):
        model = SystemConfig
        fields = (
            "pk",
            "id",
            "device",
            "fqdn",
            "default_gateway",
            "ssh_port",
            "ssh_password_auth",
            "location",
            "contact",
            "tags",
            "created",
            "last_updated",
            "ssh_host",
            "ssh_user",
            "vlan_trunk",
            "dhcp_engine",
            "config_history_count",
            "allow_unsupported_transceiver",
        )
        default_columns = ("device", "fqdn", "default_gateway", "ssh_port", "location", "contact")


class SNMPConfigTable(NetBoxTable):
    device: tables.Column = tables.Column(linkify=True)
    enabled: columns.BooleanColumn = columns.BooleanColumn()
    tags: columns.TagColumn = columns.TagColumn(url_name="plugins:netbox_system_services:snmpconfig_list")

    class Meta(NetBoxTable.Meta):
        model = SNMPConfig
        fields = ("pk", "id", "device", "enabled", "listen_interface", "tags", "created", "last_updated")
        default_columns = ("device", "enabled", "listen_interface")


class SNMPCommunityTable(NetBoxTable):
    snmp_config: tables.Column = tables.Column(linkify=True)
    name: tables.Column = tables.Column(linkify=True)
    access: columns.ChoiceFieldColumn = columns.ChoiceFieldColumn()
    restricted: columns.BooleanColumn = columns.BooleanColumn()
    tags: columns.TagColumn = columns.TagColumn(url_name="plugins:netbox_system_services:snmpcommunity_list")

    class Meta(NetBoxTable.Meta):
        model = SNMPCommunity
        fields = ("pk", "id", "snmp_config", "name", "access", "restricted", "tags", "created", "last_updated")
        default_columns = ("snmp_config", "name", "access", "restricted")


class SNMPTrapTargetTable(NetBoxTable):
    snmp_config: tables.Column = tables.Column(linkify=True)
    target: tables.Column = tables.Column(linkify=True)
    version: columns.ChoiceFieldColumn = columns.ChoiceFieldColumn()
    tags: columns.TagColumn = columns.TagColumn(url_name="plugins:netbox_system_services:snmptraptarget_list")

    class Meta(NetBoxTable.Meta):
        model = SNMPTrapTarget
        fields = (
            "pk",
            "id",
            "snmp_config",
            "target",
            "port",
            "version",
            "community_ref",
            "tags",
            "created",
            "last_updated",
        )
        default_columns = ("snmp_config", "target", "port", "version", "community_ref")


class SyslogConfigTable(NetBoxTable):
    device: tables.Column = tables.Column(linkify=True)
    severity: columns.ChoiceFieldColumn = columns.ChoiceFieldColumn()
    facility: columns.ChoiceFieldColumn = columns.ChoiceFieldColumn()
    tags: columns.TagColumn = columns.TagColumn(url_name="plugins:netbox_system_services:syslogconfig_list")

    class Meta(NetBoxTable.Meta):
        model = SyslogConfig
        fields = (
            "pk",
            "id",
            "device",
            "severity",
            "facility",
            "retention_days",
            "filter_string",
            "tags",
            "created",
            "last_updated",
        )
        default_columns = ("device", "severity", "facility", "retention_days")


class SyslogServerTable(NetBoxTable):
    syslog_config: tables.Column = tables.Column(linkify=True)
    host: tables.Column = tables.Column(linkify=True)
    transport: columns.ChoiceFieldColumn = columns.ChoiceFieldColumn()
    tags: columns.TagColumn = columns.TagColumn(url_name="plugins:netbox_system_services:syslogserver_list")

    class Meta(NetBoxTable.Meta):
        model = SyslogServer
        fields = ("pk", "id", "syslog_config", "host", "port", "transport", "tags", "created", "last_updated")
        default_columns = ("syslog_config", "host", "port", "transport")


class NTPConfigTable(NetBoxTable):
    device: tables.Column = tables.Column(linkify=True)
    enabled: columns.BooleanColumn = columns.BooleanColumn()
    broadcast: columns.BooleanColumn = columns.BooleanColumn()
    serve_lan: columns.BooleanColumn = columns.BooleanColumn()
    tags: columns.TagColumn = columns.TagColumn(url_name="plugins:netbox_system_services:ntpconfig_list")

    class Meta(NetBoxTable.Meta):
        model = NTPConfig
        fields = ("pk", "id", "device", "enabled", "broadcast", "serve_lan", "tags", "created", "last_updated")
        default_columns = ("device", "enabled", "broadcast", "serve_lan")


class NTPServerTable(NetBoxTable):
    ntp_config: tables.Column = tables.Column(linkify=True)
    host: tables.Column = tables.Column(linkify=True)
    prefer: columns.BooleanColumn = columns.BooleanColumn()
    tags: columns.TagColumn = columns.TagColumn(url_name="plugins:netbox_system_services:ntpserver_list")

    class Meta(NetBoxTable.Meta):
        model = NTPServer
        fields = ("pk", "id", "ntp_config", "host", "prefer", "tags", "created", "last_updated")
        default_columns = ("ntp_config", "host", "prefer")


class DNSResolverConfigTable(NetBoxTable):
    device: tables.Column = tables.Column(linkify=True)
    mode: columns.ChoiceFieldColumn = columns.ChoiceFieldColumn()
    tags: columns.TagColumn = columns.TagColumn(url_name="plugins:netbox_system_services:dnsresolverconfig_list")
    nameservers: columns.ArrayColumn = columns.ArrayColumn(empty_values=NO_ITEMS)
    search_domains: columns.ArrayColumn = columns.ArrayColumn(empty_values=NO_ITEMS)

    class Meta(NetBoxTable.Meta):
        model = DNSResolverConfig
        fields = ("pk", "id", "device", "mode", "nameservers", "search_domains", "tags", "created", "last_updated")
        default_columns = ("device", "mode", "nameservers", "search_domains")


class DnsForwardZoneTable(NetBoxTable):
    device: tables.Column = tables.Column(linkify=True)
    domain: tables.Column = tables.Column(linkify=True)
    backend: columns.ChoiceFieldColumn = columns.ChoiceFieldColumn()
    tcp_upstream: columns.BooleanColumn = columns.BooleanColumn()
    tags: columns.TagColumn = columns.TagColumn(url_name="plugins:netbox_system_services:dnsforwardzone_list")

    class Meta(NetBoxTable.Meta):
        model = DnsForwardZone
        fields = (
            "pk",
            "id",
            "device",
            "domain",
            "server",
            "port",
            "backend",
            "tcp_upstream",
            "description",
            "tags",
            "created",
            "last_updated",
        )
        default_columns = ("device", "domain", "server", "port", "backend")


class SystemTunableTable(NetBoxTable):
    device: tables.Column = tables.Column(linkify=True)
    name: tables.Column = tables.Column(linkify=True)
    tags: columns.TagColumn = columns.TagColumn(url_name="plugins:netbox_system_services:systemtunable_list")

    class Meta(NetBoxTable.Meta):
        model = SystemTunable
        fields = ("pk", "id", "device", "name", "value", "description", "tags", "created", "last_updated")
        default_columns = ("device", "name", "value")


class DynamicDNSRecordTable(NetBoxTable):
    device: tables.Column = tables.Column(linkify=True)
    fqdn: tables.Column = tables.Column(linkify=True)
    enabled: columns.BooleanColumn = columns.BooleanColumn()
    tags: columns.TagColumn = columns.TagColumn(url_name="plugins:netbox_system_services:dynamicdnsrecord_list")

    class Meta(NetBoxTable.Meta):
        model = DynamicDNSRecord
        fields = (
            "pk",
            "id",
            "device",
            "fqdn",
            "zone",
            "service",
            "credential_ref",
            "check_ip_method",
            "enabled",
            "tags",
            "created",
            "last_updated",
        )
        default_columns = ("device", "fqdn", "service", "enabled")


class HostMemoryConfigTable(NetBoxTable):
    device: tables.Column = tables.Column(linkify=True)
    zram_algorithm: columns.ChoiceFieldColumn = columns.ChoiceFieldColumn()
    tags: columns.TagColumn = columns.TagColumn(url_name="plugins:netbox_system_services:hostmemoryconfig_list")

    class Meta(NetBoxTable.Meta):
        model = HostMemoryConfig
        fields = (
            "pk",
            "id",
            "device",
            "swappiness",
            "swap_file_size_mb",
            "zram_percent",
            "zram_size_mb",
            "zram_algorithm",
            "zram_priority",
            "tags",
            "created",
            "last_updated",
        )
        default_columns = ("device", "swappiness", "swap_file_size_mb", "zram_percent", "zram_algorithm")


class WakeOnLanConfigTable(NetBoxTable):
    device: tables.Column = tables.Column(linkify=True)
    interface: tables.Column = tables.Column(linkify=True)
    enabled: columns.BooleanColumn = columns.BooleanColumn()
    mode: columns.ChoiceFieldColumn = columns.ChoiceFieldColumn()
    is_waker: columns.BooleanColumn = columns.BooleanColumn()
    tags: columns.TagColumn = columns.TagColumn(url_name="plugins:netbox_system_services:wakeonlanconfig_list")

    class Meta(NetBoxTable.Meta):
        model = WakeOnLanConfig
        fields = ("pk", "id", "device", "enabled", "interface", "mode", "is_waker", "tags", "created", "last_updated")
        default_columns = ("device", "enabled", "interface", "mode", "is_waker")


class WakeOnLanTargetTable(NetBoxTable):
    config: tables.Column = tables.Column(linkify=True)
    target_device: tables.Column = tables.Column(linkify=True)
    tags: columns.TagColumn = columns.TagColumn(url_name="plugins:netbox_system_services:wakeonlantarget_list")

    class Meta(NetBoxTable.Meta):
        model = WakeOnLanTarget
        fields = ("pk", "id", "config", "target_device", "tags", "created", "last_updated")
        default_columns = ("config", "target_device")


class DeviceAccessGroupTable(NetBoxTable):
    device: tables.Column = tables.Column(linkify=True)
    name: tables.Column = tables.Column(linkify=True)
    privileges: columns.ArrayColumn = columns.ArrayColumn(empty_values=NO_ITEMS)
    tags: columns.TagColumn = columns.TagColumn(url_name="plugins:netbox_system_services:deviceaccessgroup_list")

    class Meta(NetBoxTable.Meta):
        model = DeviceAccessGroup
        fields = ("pk", "id", "device", "name", "privileges", "description", "tags", "created", "last_updated")
        default_columns = ("device", "name", "privileges")


class DeviceLocalAccountTable(NetBoxTable):
    device: tables.Column = tables.Column(linkify=True)
    name: tables.Column = tables.Column(linkify=True)
    group: tables.Column = tables.Column(linkify=True)
    enabled: columns.BooleanColumn = columns.BooleanColumn()
    api_key: columns.BooleanColumn = columns.BooleanColumn()
    tags: columns.TagColumn = columns.TagColumn(url_name="plugins:netbox_system_services:devicelocalaccount_list")

    class Meta(NetBoxTable.Meta):
        model = DeviceLocalAccount
        fields = (
            "pk",
            "id",
            "device",
            "name",
            "group",
            "enabled",
            "api_key",
            "secret_ref",
            "description",
            "tags",
            "created",
            "last_updated",
        )
        default_columns = ("device", "name", "group", "enabled", "api_key")


class ResolverZoneTable(NetBoxTable):
    device: tables.Column = tables.Column(linkify=True)
    zone: tables.Column = tables.Column(linkify=True)
    tags: columns.TagColumn = columns.TagColumn(url_name="plugins:netbox_system_services:resolverzone_list")

    class Meta(NetBoxTable.Meta):
        model = ResolverZone
        fields = ("pk", "id", "device", "zone", "description", "tags", "created", "last_updated")
        default_columns = ("device", "zone", "description")


class ResolverBlocklistTable(NetBoxTable):
    device: tables.Column = tables.Column(linkify=True)
    name: tables.Column = tables.Column(linkify=True)
    wildcard: columns.BooleanColumn = columns.BooleanColumn()
    tags: columns.TagColumn = columns.TagColumn(url_name="plugins:netbox_system_services:resolverblocklist_list")
    domains: columns.ArrayColumn = columns.ArrayColumn(empty_values=NO_ITEMS)

    class Meta(NetBoxTable.Meta):
        model = ResolverBlocklist
        fields = (
            "pk",
            "id",
            "device",
            "name",
            "domains",
            "wildcard",
            "source",
            "description",
            "tags",
            "created",
            "last_updated",
        )
        default_columns = ("device", "name", "wildcard", "source")


class ResolverDnsblTable(NetBoxTable):
    device: tables.Column = tables.Column(linkify=True)
    enabled: columns.BooleanColumn = columns.BooleanColumn()
    nxdomain: columns.BooleanColumn = columns.BooleanColumn()
    tags: columns.TagColumn = columns.TagColumn(url_name="plugins:netbox_system_services:resolverdnsbl_list")
    feeds: columns.ArrayColumn = columns.ArrayColumn(empty_values=NO_ITEMS)
    lists: columns.ArrayColumn = columns.ArrayColumn(empty_values=NO_ITEMS)
    whitelist: columns.ArrayColumn = columns.ArrayColumn(empty_values=NO_ITEMS)

    class Meta(NetBoxTable.Meta):
        model = ResolverDnsbl
        fields = (
            "pk",
            "id",
            "device",
            "enabled",
            "feeds",
            "lists",
            "whitelist",
            "nxdomain",
            "tags",
            "created",
            "last_updated",
        )
        default_columns = ("device", "enabled", "feeds", "nxdomain")


class SiteDefaultsTable(NetBoxTable):
    site: tables.Column = tables.Column(linkify=True)
    tags: columns.TagColumn = columns.TagColumn(url_name="plugins:netbox_system_services:sitedefaults_list")
    dns_upstream: columns.ArrayColumn = columns.ArrayColumn(empty_values=NO_ITEMS)
    ntp_servers: columns.ArrayColumn = columns.ArrayColumn(empty_values=NO_ITEMS)

    class Meta(NetBoxTable.Meta):
        model = SiteDefaults
        fields = (
            "pk",
            "id",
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
            "tags",
            "created",
            "last_updated",
        )
        default_columns = ("site", "dns_upstream", "ntp_servers", "syslog_host", "snmp_community_name")
