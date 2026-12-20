# SPDX-License-Identifier: AGPL-3.0-or-later
from typing import ClassVar

import django_filters
from dcim.models import Device, Site
from django.db.models import Q, QuerySet
from netbox.filtersets import NetBoxModelFilterSet
from netbox_dns.models import Zone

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

# Explicit FK filters: django-filter does NOT derive `<fk>_id` from a bare FK in Meta.fields,
# so `?device_id=` would be silently ignored. NetBox convention is `<fk>_id` (by PK) +
# `<fk>` (by natural key/name).


class _DeviceFilterMixin(NetBoxModelFilterSet):
    device_id: django_filters.ModelMultipleChoiceFilter = django_filters.ModelMultipleChoiceFilter(
        field_name="device", queryset=Device.objects.all(), label="Device (ID)"
    )
    device: django_filters.ModelMultipleChoiceFilter = django_filters.ModelMultipleChoiceFilter(
        field_name="device__name",
        to_field_name="name",
        queryset=Device.objects.all(),
        label="Device (name)",
    )


class SystemConfigFilterSet(_DeviceFilterMixin):
    class Meta:
        model = SystemConfig
        fields: ClassVar[tuple[str, ...]] = (
            "id",
            "default_gateway",
            "location",
            "contact",
            "config_history_count",
            "allow_unsupported_transceiver",
        )

    def search(self, queryset: QuerySet[SystemConfig], name: str, value: str) -> QuerySet[SystemConfig]:
        return queryset.filter(
            Q(device__name__icontains=value) | Q(location__icontains=value) | Q(contact__icontains=value)
        )


class SNMPConfigFilterSet(_DeviceFilterMixin):
    class Meta:
        model = SNMPConfig
        fields: ClassVar[tuple[str, ...]] = ("id", "enabled", "listen_interface")

    def search(self, queryset: QuerySet[SNMPConfig], name: str, value: str) -> QuerySet[SNMPConfig]:
        return queryset.filter(Q(device__name__icontains=value) | Q(listen_interface__icontains=value))


class SNMPCommunityFilterSet(NetBoxModelFilterSet):
    snmp_config_id: django_filters.ModelMultipleChoiceFilter = django_filters.ModelMultipleChoiceFilter(
        field_name="snmp_config", queryset=SNMPConfig.objects.all(), label="SNMP Config (ID)"
    )
    access: django_filters.MultipleChoiceFilter = django_filters.MultipleChoiceFilter(choices=SNMPAccessChoices)

    class Meta:
        model = SNMPCommunity
        fields: ClassVar[tuple[str, ...]] = ("id", "name", "restricted")

    def search(self, queryset: QuerySet[SNMPCommunity], name: str, value: str) -> QuerySet[SNMPCommunity]:
        return queryset.filter(Q(name__icontains=value))


class SNMPTrapTargetFilterSet(NetBoxModelFilterSet):
    snmp_config_id: django_filters.ModelMultipleChoiceFilter = django_filters.ModelMultipleChoiceFilter(
        field_name="snmp_config", queryset=SNMPConfig.objects.all(), label="SNMP Config (ID)"
    )
    version: django_filters.MultipleChoiceFilter = django_filters.MultipleChoiceFilter(choices=SNMPVersionChoices)

    class Meta:
        model = SNMPTrapTarget
        fields: ClassVar[tuple[str, ...]] = ("id", "target", "port", "community_ref")

    def search(self, queryset: QuerySet[SNMPTrapTarget], name: str, value: str) -> QuerySet[SNMPTrapTarget]:
        return queryset.filter(Q(target__icontains=value) | Q(community_ref__icontains=value))


class SyslogConfigFilterSet(_DeviceFilterMixin):
    severity: django_filters.MultipleChoiceFilter = django_filters.MultipleChoiceFilter(choices=SyslogSeverityChoices)
    facility: django_filters.MultipleChoiceFilter = django_filters.MultipleChoiceFilter(choices=SyslogFacilityChoices)

    class Meta:
        model = SyslogConfig
        fields: ClassVar[tuple[str, ...]] = ("id", "retention_days")

    def search(self, queryset: QuerySet[SyslogConfig], name: str, value: str) -> QuerySet[SyslogConfig]:
        return queryset.filter(Q(device__name__icontains=value))


class SyslogServerFilterSet(NetBoxModelFilterSet):
    syslog_config_id: django_filters.ModelMultipleChoiceFilter = django_filters.ModelMultipleChoiceFilter(
        field_name="syslog_config", queryset=SyslogConfig.objects.all(), label="Syslog Config (ID)"
    )
    transport: django_filters.MultipleChoiceFilter = django_filters.MultipleChoiceFilter(choices=SyslogTransportChoices)

    class Meta:
        model = SyslogServer
        fields: ClassVar[tuple[str, ...]] = ("id", "host", "port")

    def search(self, queryset: QuerySet[SyslogServer], name: str, value: str) -> QuerySet[SyslogServer]:
        return queryset.filter(Q(host__icontains=value))


class NTPConfigFilterSet(_DeviceFilterMixin):
    class Meta:
        model = NTPConfig
        fields: ClassVar[tuple[str, ...]] = ("id", "enabled", "broadcast", "serve_lan")

    def search(self, queryset: QuerySet[NTPConfig], name: str, value: str) -> QuerySet[NTPConfig]:
        return queryset.filter(Q(device__name__icontains=value))


class NTPServerFilterSet(NetBoxModelFilterSet):
    ntp_config_id: django_filters.ModelMultipleChoiceFilter = django_filters.ModelMultipleChoiceFilter(
        field_name="ntp_config", queryset=NTPConfig.objects.all(), label="NTP Config (ID)"
    )

    class Meta:
        model = NTPServer
        fields: ClassVar[tuple[str, ...]] = ("id", "host", "prefer")

    def search(self, queryset: QuerySet[NTPServer], name: str, value: str) -> QuerySet[NTPServer]:
        return queryset.filter(Q(host__icontains=value))


class DNSResolverConfigFilterSet(_DeviceFilterMixin):
    mode: django_filters.MultipleChoiceFilter = django_filters.MultipleChoiceFilter(choices=DNSResolverModeChoices)

    class Meta:
        model = DNSResolverConfig
        fields: ClassVar[tuple[str, ...]] = ("id",)

    def search(self, queryset: QuerySet[DNSResolverConfig], name: str, value: str) -> QuerySet[DNSResolverConfig]:
        return queryset.filter(Q(device__name__icontains=value))


class DnsForwardZoneFilterSet(_DeviceFilterMixin):
    backend: django_filters.MultipleChoiceFilter = django_filters.MultipleChoiceFilter(choices=DNSForwardBackendChoices)

    class Meta:
        model = DnsForwardZone
        fields: ClassVar[tuple[str, ...]] = ("id", "domain", "server", "port", "tcp_upstream", "description")

    def search(self, queryset: QuerySet[DnsForwardZone], name: str, value: str) -> QuerySet[DnsForwardZone]:
        return queryset.filter(
            Q(device__name__icontains=value) | Q(domain__icontains=value) | Q(server__icontains=value)
        )


class SystemTunableFilterSet(_DeviceFilterMixin):
    class Meta:
        model = SystemTunable
        fields: ClassVar[tuple[str, ...]] = ("id", "name", "value", "description")

    def search(self, queryset: QuerySet[SystemTunable], name: str, value: str) -> QuerySet[SystemTunable]:
        return queryset.filter(Q(device__name__icontains=value) | Q(name__icontains=value) | Q(value__icontains=value))


class DynamicDNSRecordFilterSet(_DeviceFilterMixin):
    class Meta:
        model = DynamicDNSRecord
        fields: ClassVar[tuple[str, ...]] = (
            "id",
            "fqdn",
            "zone",
            "service",
            "credential_ref",
            "check_ip_method",
            "enabled",
        )

    def search(self, queryset: QuerySet[DynamicDNSRecord], name: str, value: str) -> QuerySet[DynamicDNSRecord]:
        return queryset.filter(Q(device__name__icontains=value) | Q(fqdn__icontains=value) | Q(zone__icontains=value))


class HostMemoryConfigFilterSet(_DeviceFilterMixin):
    zram_algorithm: django_filters.MultipleChoiceFilter = django_filters.MultipleChoiceFilter(
        choices=ZramAlgorithmChoices
    )

    class Meta:
        model = HostMemoryConfig
        fields: ClassVar[tuple[str, ...]] = (
            "id",
            "swappiness",
            "swap_file_size_mb",
            "zram_percent",
            "zram_size_mb",
            "zram_priority",
        )

    def search(self, queryset: QuerySet[HostMemoryConfig], name: str, value: str) -> QuerySet[HostMemoryConfig]:
        return queryset.filter(Q(device__name__icontains=value))


class WakeOnLanConfigFilterSet(_DeviceFilterMixin):
    mode: django_filters.MultipleChoiceFilter = django_filters.MultipleChoiceFilter(choices=WakeOnLanModeChoices)

    class Meta:
        model = WakeOnLanConfig
        fields: ClassVar[tuple[str, ...]] = ("id", "enabled", "is_waker")

    def search(self, queryset: QuerySet[WakeOnLanConfig], name: str, value: str) -> QuerySet[WakeOnLanConfig]:
        return queryset.filter(Q(device__name__icontains=value))


class WakeOnLanTargetFilterSet(NetBoxModelFilterSet):
    config_id: django_filters.ModelMultipleChoiceFilter = django_filters.ModelMultipleChoiceFilter(
        field_name="config", queryset=WakeOnLanConfig.objects.all(), label="WoL Config (ID)"
    )
    target_device_id: django_filters.ModelMultipleChoiceFilter = django_filters.ModelMultipleChoiceFilter(
        field_name="target_device", queryset=Device.objects.all(), label="Target Device (ID)"
    )

    class Meta:
        model = WakeOnLanTarget
        fields: ClassVar[tuple[str, ...]] = ("id",)

    def search(self, queryset: QuerySet[WakeOnLanTarget], name: str, value: str) -> QuerySet[WakeOnLanTarget]:
        return queryset.filter(Q(config__device__name__icontains=value) | Q(target_device__name__icontains=value))


class DnsHostAliasFilterSet(NetBoxModelFilterSet):
    device_id: django_filters.ModelMultipleChoiceFilter = django_filters.ModelMultipleChoiceFilter(
        field_name="device", queryset=Device.objects.all(), label="Device (ID)"
    )

    class Meta:
        model = DnsHostAlias
        fields: ClassVar[tuple[str, ...]] = ("id",)

    def search(self, queryset: QuerySet[DnsHostAlias], name: str, value: str) -> QuerySet[DnsHostAlias]:
        return queryset.filter(Q(hostname__icontains=value) | Q(device__name__icontains=value))


class DnsmasqHostFilterSet(NetBoxModelFilterSet):
    device_id: django_filters.ModelMultipleChoiceFilter = django_filters.ModelMultipleChoiceFilter(
        field_name="device", queryset=Device.objects.all(), label="Device (ID)"
    )

    class Meta:
        model = DnsmasqHost
        fields: ClassVar[tuple[str, ...]] = ("id",)

    def search(self, queryset: QuerySet[DnsmasqHost], name: str, value: str) -> QuerySet[DnsmasqHost]:
        return queryset.filter(Q(hostname__icontains=value) | Q(device__name__icontains=value))


class DeviceCLILineFilterSet(NetBoxModelFilterSet):
    device_id: django_filters.ModelMultipleChoiceFilter = django_filters.ModelMultipleChoiceFilter(
        field_name="device", queryset=Device.objects.all(), label="Device (ID)"
    )

    class Meta:
        model = DeviceCLILine
        fields: ClassVar[tuple[str, ...]] = ("id",)

    def search(self, queryset: QuerySet[DeviceCLILine], name: str, value: str) -> QuerySet[DeviceCLILine]:
        return queryset.filter(Q(line__icontains=value) | Q(device__name__icontains=value))


class DeviceAccessGroupFilterSet(_DeviceFilterMixin):
    class Meta:
        model = DeviceAccessGroup
        fields: ClassVar[tuple[str, ...]] = ("id", "name", "description")

    def search(self, queryset: QuerySet[DeviceAccessGroup], name: str, value: str) -> QuerySet[DeviceAccessGroup]:
        return queryset.filter(Q(device__name__icontains=value) | Q(name__icontains=value))


class DeviceLocalAccountFilterSet(_DeviceFilterMixin):
    group_id: django_filters.ModelMultipleChoiceFilter = django_filters.ModelMultipleChoiceFilter(
        field_name="group", queryset=DeviceAccessGroup.objects.all(), label="Group (ID)"
    )

    class Meta:
        model = DeviceLocalAccount
        fields: ClassVar[tuple[str, ...]] = ("id", "name", "enabled", "api_key", "secret_ref", "description")

    def search(self, queryset: QuerySet[DeviceLocalAccount], name: str, value: str) -> QuerySet[DeviceLocalAccount]:
        return queryset.filter(
            Q(device__name__icontains=value) | Q(name__icontains=value) | Q(group__name__icontains=value)
        )


class ResolverZoneFilterSet(_DeviceFilterMixin):
    zone_id: django_filters.ModelMultipleChoiceFilter = django_filters.ModelMultipleChoiceFilter(
        field_name="zone", queryset=Zone.objects.all(), label="Zone (ID)"
    )
    zone: django_filters.ModelMultipleChoiceFilter = django_filters.ModelMultipleChoiceFilter(
        field_name="zone__name", to_field_name="name", queryset=Zone.objects.all(), label="Zone (name)"
    )

    class Meta:
        model: type[ResolverZone] = ResolverZone
        fields: ClassVar[tuple[str, ...]] = ("id", "description")

    def search(self, queryset: QuerySet[ResolverZone], name: str, value: str) -> QuerySet[ResolverZone]:
        return queryset.filter(Q(device__name__icontains=value) | Q(zone__name__icontains=value))


class ResolverBlocklistFilterSet(_DeviceFilterMixin):
    class Meta:
        model = ResolverBlocklist
        fields: ClassVar[tuple[str, ...]] = ("id", "name", "wildcard", "source", "description")

    def search(self, queryset: QuerySet[ResolverBlocklist], name: str, value: str) -> QuerySet[ResolverBlocklist]:
        return queryset.filter(
            Q(device__name__icontains=value) | Q(name__icontains=value) | Q(domains__contains=[value.lower()])
        )


class ResolverDnsblFilterSet(_DeviceFilterMixin):
    class Meta:
        model = ResolverDnsbl
        fields: ClassVar[tuple[str, ...]] = ("id", "enabled", "nxdomain")

    def search(self, queryset: QuerySet[ResolverDnsbl], name: str, value: str) -> QuerySet[ResolverDnsbl]:
        return queryset.filter(Q(device__name__icontains=value))


class SiteDefaultsFilterSet(NetBoxModelFilterSet):
    site_id: django_filters.ModelMultipleChoiceFilter = django_filters.ModelMultipleChoiceFilter(
        field_name="site", queryset=Site.objects.all(), label="Site (ID)"
    )
    site: django_filters.ModelMultipleChoiceFilter = django_filters.ModelMultipleChoiceFilter(
        field_name="site__slug", to_field_name="slug", queryset=Site.objects.all(), label="Site (slug)"
    )

    class Meta:
        model = SiteDefaults
        fields: ClassVar[tuple[str, ...]] = (
            "id",
            "dns_search_domain",
            "syslog_host",
            "syslog_transport",
            "snmp_community_name",
            "snmp_trap_host",
        )

    def search(self, queryset: QuerySet[SiteDefaults], name: str, value: str) -> QuerySet[SiteDefaults]:
        return queryset.filter(Q(site__name__icontains=value) | Q(dns_search_domain__icontains=value))
