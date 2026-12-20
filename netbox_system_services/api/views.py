# SPDX-License-Identifier: AGPL-3.0-or-later
from __future__ import annotations

from typing import TYPE_CHECKING

from netbox.api.viewsets import NetBoxModelViewSet

from .. import filtersets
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
)
from .serializers import (
    DeviceAccessGroupSerializer,
    DeviceCLILineSerializer,
    DeviceLocalAccountSerializer,
    DnsForwardZoneSerializer,
    DnsHostAliasSerializer,
    DnsmasqHostSerializer,
    DNSResolverConfigSerializer,
    DynamicDNSRecordSerializer,
    HostMemoryConfigSerializer,
    NTPConfigSerializer,
    NTPServerSerializer,
    ResolverBlocklistSerializer,
    ResolverDnsblSerializer,
    ResolverZoneSerializer,
    SiteDefaultsSerializer,
    SNMPCommunitySerializer,
    SNMPConfigSerializer,
    SNMPTrapTargetSerializer,
    SyslogConfigSerializer,
    SyslogServerSerializer,
    SystemConfigSerializer,
    SystemTunableSerializer,
    WakeOnLanConfigSerializer,
    WakeOnLanTargetSerializer,
)

if TYPE_CHECKING:
    from django.db.models import QuerySet
    from rest_framework.serializers import BaseSerializer


class SystemConfigViewSet(NetBoxModelViewSet):
    queryset: QuerySet[SystemConfig] = SystemConfig.objects.prefetch_related("device", "tags")
    serializer_class: type[BaseSerializer] | None = SystemConfigSerializer
    filterset_class = filtersets.SystemConfigFilterSet


class SNMPConfigViewSet(NetBoxModelViewSet):
    queryset: QuerySet[SNMPConfig] = SNMPConfig.objects.prefetch_related("device", "tags")
    serializer_class: type[BaseSerializer] | None = SNMPConfigSerializer
    filterset_class = filtersets.SNMPConfigFilterSet


class SNMPCommunityViewSet(NetBoxModelViewSet):
    queryset: QuerySet[SNMPCommunity] = SNMPCommunity.objects.prefetch_related("snmp_config", "tags")
    serializer_class: type[BaseSerializer] | None = SNMPCommunitySerializer
    filterset_class = filtersets.SNMPCommunityFilterSet


class SNMPTrapTargetViewSet(NetBoxModelViewSet):
    queryset: QuerySet[SNMPTrapTarget] = SNMPTrapTarget.objects.prefetch_related("snmp_config", "tags")
    serializer_class: type[BaseSerializer] | None = SNMPTrapTargetSerializer
    filterset_class = filtersets.SNMPTrapTargetFilterSet


class SyslogConfigViewSet(NetBoxModelViewSet):
    queryset: QuerySet[SyslogConfig] = SyslogConfig.objects.prefetch_related("device", "tags")
    serializer_class: type[BaseSerializer] | None = SyslogConfigSerializer
    filterset_class = filtersets.SyslogConfigFilterSet


class SyslogServerViewSet(NetBoxModelViewSet):
    queryset: QuerySet[SyslogServer] = SyslogServer.objects.prefetch_related("syslog_config", "tags")
    serializer_class: type[BaseSerializer] | None = SyslogServerSerializer
    filterset_class = filtersets.SyslogServerFilterSet


class NTPConfigViewSet(NetBoxModelViewSet):
    queryset: QuerySet[NTPConfig] = NTPConfig.objects.prefetch_related("device", "tags")
    serializer_class: type[BaseSerializer] | None = NTPConfigSerializer
    filterset_class = filtersets.NTPConfigFilterSet


class NTPServerViewSet(NetBoxModelViewSet):
    queryset: QuerySet[NTPServer] = NTPServer.objects.prefetch_related("ntp_config", "tags")
    serializer_class: type[BaseSerializer] | None = NTPServerSerializer
    filterset_class = filtersets.NTPServerFilterSet


class DNSResolverConfigViewSet(NetBoxModelViewSet):
    queryset: QuerySet[DNSResolverConfig] = DNSResolverConfig.objects.prefetch_related("device", "tags")
    serializer_class: type[BaseSerializer] | None = DNSResolverConfigSerializer
    filterset_class = filtersets.DNSResolverConfigFilterSet


class DnsForwardZoneViewSet(NetBoxModelViewSet):
    queryset: QuerySet[DnsForwardZone] = DnsForwardZone.objects.prefetch_related("device", "tags")
    serializer_class: type[BaseSerializer] | None = DnsForwardZoneSerializer
    filterset_class = filtersets.DnsForwardZoneFilterSet


class SystemTunableViewSet(NetBoxModelViewSet):
    queryset: QuerySet[SystemTunable] = SystemTunable.objects.prefetch_related("device", "tags")
    serializer_class: type[BaseSerializer] | None = SystemTunableSerializer
    filterset_class = filtersets.SystemTunableFilterSet


class DynamicDNSRecordViewSet(NetBoxModelViewSet):
    queryset: QuerySet[DynamicDNSRecord] = DynamicDNSRecord.objects.prefetch_related("device", "tags")
    serializer_class: type[BaseSerializer] | None = DynamicDNSRecordSerializer
    filterset_class = filtersets.DynamicDNSRecordFilterSet


class HostMemoryConfigViewSet(NetBoxModelViewSet):
    queryset: QuerySet[HostMemoryConfig] = HostMemoryConfig.objects.prefetch_related("device", "tags")
    serializer_class: type[BaseSerializer] | None = HostMemoryConfigSerializer
    filterset_class = filtersets.HostMemoryConfigFilterSet


class WakeOnLanConfigViewSet(NetBoxModelViewSet):
    queryset: QuerySet[WakeOnLanConfig] = WakeOnLanConfig.objects.prefetch_related("device", "interface", "tags")
    serializer_class: type[BaseSerializer] | None = WakeOnLanConfigSerializer
    filterset_class = filtersets.WakeOnLanConfigFilterSet


class WakeOnLanTargetViewSet(NetBoxModelViewSet):
    queryset: QuerySet[WakeOnLanTarget] = WakeOnLanTarget.objects.prefetch_related("config", "target_device", "tags")
    serializer_class: type[BaseSerializer] | None = WakeOnLanTargetSerializer
    filterset_class = filtersets.WakeOnLanTargetFilterSet


class DnsHostAliasViewSet(NetBoxModelViewSet):
    queryset: QuerySet[DnsHostAlias] = DnsHostAlias.objects.prefetch_related("device", "tags")
    serializer_class: type[BaseSerializer] | None = DnsHostAliasSerializer
    filterset_class = filtersets.DnsHostAliasFilterSet


class DnsmasqHostViewSet(NetBoxModelViewSet):
    queryset: QuerySet[DnsmasqHost] = DnsmasqHost.objects.prefetch_related("device", "tags")
    serializer_class: type[BaseSerializer] | None = DnsmasqHostSerializer
    filterset_class = filtersets.DnsmasqHostFilterSet


class DeviceCLILineViewSet(NetBoxModelViewSet):
    queryset: QuerySet[DeviceCLILine] = DeviceCLILine.objects.prefetch_related("device", "tags")
    serializer_class: type[BaseSerializer] | None = DeviceCLILineSerializer
    filterset_class = filtersets.DeviceCLILineFilterSet


class DeviceAccessGroupViewSet(NetBoxModelViewSet):
    queryset: QuerySet[DeviceAccessGroup] = DeviceAccessGroup.objects.prefetch_related("device", "tags")
    serializer_class: type[BaseSerializer] | None = DeviceAccessGroupSerializer
    filterset_class = filtersets.DeviceAccessGroupFilterSet


class DeviceLocalAccountViewSet(NetBoxModelViewSet):
    queryset: QuerySet[DeviceLocalAccount] = DeviceLocalAccount.objects.prefetch_related("device", "group", "tags")
    serializer_class: type[BaseSerializer] | None = DeviceLocalAccountSerializer
    filterset_class = filtersets.DeviceLocalAccountFilterSet


class ResolverZoneViewSet(NetBoxModelViewSet):
    queryset: QuerySet[ResolverZone] = ResolverZone.objects.prefetch_related("device", "zone", "tags")
    serializer_class: type[BaseSerializer] | None = ResolverZoneSerializer
    filterset_class = filtersets.ResolverZoneFilterSet


class ResolverBlocklistViewSet(NetBoxModelViewSet):
    queryset: QuerySet[ResolverBlocklist] = ResolverBlocklist.objects.prefetch_related("device", "tags")
    serializer_class: type[BaseSerializer] | None = ResolverBlocklistSerializer
    filterset_class = filtersets.ResolverBlocklistFilterSet


class ResolverDnsblViewSet(NetBoxModelViewSet):
    queryset: QuerySet[ResolverDnsbl] = ResolverDnsbl.objects.prefetch_related("device", "tags")
    serializer_class: type[BaseSerializer] | None = ResolverDnsblSerializer
    filterset_class = filtersets.ResolverDnsblFilterSet


class SiteDefaultsViewSet(NetBoxModelViewSet):
    queryset: QuerySet[SiteDefaults] = SiteDefaults.objects.prefetch_related("site", "tags")
    serializer_class: type[BaseSerializer] | None = SiteDefaultsSerializer
    filterset_class = filtersets.SiteDefaultsFilterSet
