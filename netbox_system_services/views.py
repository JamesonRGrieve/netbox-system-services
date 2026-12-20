# SPDX-License-Identifier: AGPL-3.0-or-later
from __future__ import annotations

from typing import TYPE_CHECKING

from netbox.views import generic

from . import filtersets, forms, models, tables
from .detail import GenericDetailView

if TYPE_CHECKING:
    from django.db.models import QuerySet


class SystemConfigView(GenericDetailView):
    queryset: QuerySet[models.SystemConfig] = models.SystemConfig.objects.all()


class SystemConfigListView(generic.ObjectListView):
    queryset: QuerySet[models.SystemConfig] = models.SystemConfig.objects.all()
    table = tables.SystemConfigTable
    filterset = filtersets.SystemConfigFilterSet
    filterset_form = forms.SystemConfigFilterForm


class SystemConfigEditView(generic.ObjectEditView):
    queryset: QuerySet[models.SystemConfig] = models.SystemConfig.objects.all()
    form = forms.SystemConfigForm


class SystemConfigDeleteView(generic.ObjectDeleteView):
    queryset: QuerySet[models.SystemConfig] = models.SystemConfig.objects.all()


class SystemConfigBulkDeleteView(generic.BulkDeleteView):
    queryset: QuerySet[models.SystemConfig] = models.SystemConfig.objects.all()
    table = tables.SystemConfigTable


class SNMPConfigView(GenericDetailView):
    queryset: QuerySet[models.SNMPConfig] = models.SNMPConfig.objects.all()


class SNMPConfigListView(generic.ObjectListView):
    queryset: QuerySet[models.SNMPConfig] = models.SNMPConfig.objects.all()
    table = tables.SNMPConfigTable
    filterset = filtersets.SNMPConfigFilterSet
    filterset_form = forms.SNMPConfigFilterForm


class SNMPConfigEditView(generic.ObjectEditView):
    queryset: QuerySet[models.SNMPConfig] = models.SNMPConfig.objects.all()
    form = forms.SNMPConfigForm


class SNMPConfigDeleteView(generic.ObjectDeleteView):
    queryset: QuerySet[models.SNMPConfig] = models.SNMPConfig.objects.all()


class SNMPConfigBulkDeleteView(generic.BulkDeleteView):
    queryset: QuerySet[models.SNMPConfig] = models.SNMPConfig.objects.all()
    table = tables.SNMPConfigTable


class SNMPCommunityView(GenericDetailView):
    queryset: QuerySet[models.SNMPCommunity] = models.SNMPCommunity.objects.all()


class SNMPCommunityListView(generic.ObjectListView):
    queryset: QuerySet[models.SNMPCommunity] = models.SNMPCommunity.objects.all()
    table = tables.SNMPCommunityTable
    filterset = filtersets.SNMPCommunityFilterSet
    filterset_form = forms.SNMPCommunityFilterForm


class SNMPCommunityEditView(generic.ObjectEditView):
    queryset: QuerySet[models.SNMPCommunity] = models.SNMPCommunity.objects.all()
    form = forms.SNMPCommunityForm


class SNMPCommunityDeleteView(generic.ObjectDeleteView):
    queryset: QuerySet[models.SNMPCommunity] = models.SNMPCommunity.objects.all()


class SNMPCommunityBulkDeleteView(generic.BulkDeleteView):
    queryset: QuerySet[models.SNMPCommunity] = models.SNMPCommunity.objects.all()
    table = tables.SNMPCommunityTable


class SNMPTrapTargetView(GenericDetailView):
    queryset: QuerySet[models.SNMPTrapTarget] = models.SNMPTrapTarget.objects.all()


class SNMPTrapTargetListView(generic.ObjectListView):
    queryset: QuerySet[models.SNMPTrapTarget] = models.SNMPTrapTarget.objects.all()
    table = tables.SNMPTrapTargetTable
    filterset = filtersets.SNMPTrapTargetFilterSet
    filterset_form = forms.SNMPTrapTargetFilterForm


class SNMPTrapTargetEditView(generic.ObjectEditView):
    queryset: QuerySet[models.SNMPTrapTarget] = models.SNMPTrapTarget.objects.all()
    form = forms.SNMPTrapTargetForm


class SNMPTrapTargetDeleteView(generic.ObjectDeleteView):
    queryset: QuerySet[models.SNMPTrapTarget] = models.SNMPTrapTarget.objects.all()


class SNMPTrapTargetBulkDeleteView(generic.BulkDeleteView):
    queryset: QuerySet[models.SNMPTrapTarget] = models.SNMPTrapTarget.objects.all()
    table = tables.SNMPTrapTargetTable


class SyslogConfigView(GenericDetailView):
    queryset: QuerySet[models.SyslogConfig] = models.SyslogConfig.objects.all()


class SyslogConfigListView(generic.ObjectListView):
    queryset: QuerySet[models.SyslogConfig] = models.SyslogConfig.objects.all()
    table = tables.SyslogConfigTable
    filterset = filtersets.SyslogConfigFilterSet
    filterset_form = forms.SyslogConfigFilterForm


class SyslogConfigEditView(generic.ObjectEditView):
    queryset: QuerySet[models.SyslogConfig] = models.SyslogConfig.objects.all()
    form = forms.SyslogConfigForm


class SyslogConfigDeleteView(generic.ObjectDeleteView):
    queryset: QuerySet[models.SyslogConfig] = models.SyslogConfig.objects.all()


class SyslogConfigBulkDeleteView(generic.BulkDeleteView):
    queryset: QuerySet[models.SyslogConfig] = models.SyslogConfig.objects.all()
    table = tables.SyslogConfigTable


class SyslogServerView(GenericDetailView):
    queryset: QuerySet[models.SyslogServer] = models.SyslogServer.objects.all()


class SyslogServerListView(generic.ObjectListView):
    queryset: QuerySet[models.SyslogServer] = models.SyslogServer.objects.all()
    table = tables.SyslogServerTable
    filterset = filtersets.SyslogServerFilterSet
    filterset_form = forms.SyslogServerFilterForm


class SyslogServerEditView(generic.ObjectEditView):
    queryset: QuerySet[models.SyslogServer] = models.SyslogServer.objects.all()
    form = forms.SyslogServerForm


class SyslogServerDeleteView(generic.ObjectDeleteView):
    queryset: QuerySet[models.SyslogServer] = models.SyslogServer.objects.all()


class SyslogServerBulkDeleteView(generic.BulkDeleteView):
    queryset: QuerySet[models.SyslogServer] = models.SyslogServer.objects.all()
    table = tables.SyslogServerTable


class NTPConfigView(GenericDetailView):
    queryset: QuerySet[models.NTPConfig] = models.NTPConfig.objects.all()


class NTPConfigListView(generic.ObjectListView):
    queryset: QuerySet[models.NTPConfig] = models.NTPConfig.objects.all()
    table = tables.NTPConfigTable
    filterset = filtersets.NTPConfigFilterSet
    filterset_form = forms.NTPConfigFilterForm


class NTPConfigEditView(generic.ObjectEditView):
    queryset: QuerySet[models.NTPConfig] = models.NTPConfig.objects.all()
    form = forms.NTPConfigForm


class NTPConfigDeleteView(generic.ObjectDeleteView):
    queryset: QuerySet[models.NTPConfig] = models.NTPConfig.objects.all()


class NTPConfigBulkDeleteView(generic.BulkDeleteView):
    queryset: QuerySet[models.NTPConfig] = models.NTPConfig.objects.all()
    table = tables.NTPConfigTable


class NTPServerView(GenericDetailView):
    queryset: QuerySet[models.NTPServer] = models.NTPServer.objects.all()


class NTPServerListView(generic.ObjectListView):
    queryset: QuerySet[models.NTPServer] = models.NTPServer.objects.all()
    table = tables.NTPServerTable
    filterset = filtersets.NTPServerFilterSet
    filterset_form = forms.NTPServerFilterForm


class NTPServerEditView(generic.ObjectEditView):
    queryset: QuerySet[models.NTPServer] = models.NTPServer.objects.all()
    form = forms.NTPServerForm


class NTPServerDeleteView(generic.ObjectDeleteView):
    queryset: QuerySet[models.NTPServer] = models.NTPServer.objects.all()


class NTPServerBulkDeleteView(generic.BulkDeleteView):
    queryset: QuerySet[models.NTPServer] = models.NTPServer.objects.all()
    table = tables.NTPServerTable


class DNSResolverConfigView(GenericDetailView):
    queryset: QuerySet[models.DNSResolverConfig] = models.DNSResolverConfig.objects.all()


class DNSResolverConfigListView(generic.ObjectListView):
    queryset: QuerySet[models.DNSResolverConfig] = models.DNSResolverConfig.objects.all()
    table = tables.DNSResolverConfigTable
    filterset = filtersets.DNSResolverConfigFilterSet
    filterset_form = forms.DNSResolverConfigFilterForm


class DNSResolverConfigEditView(generic.ObjectEditView):
    queryset: QuerySet[models.DNSResolverConfig] = models.DNSResolverConfig.objects.all()
    form = forms.DNSResolverConfigForm


class DNSResolverConfigDeleteView(generic.ObjectDeleteView):
    queryset: QuerySet[models.DNSResolverConfig] = models.DNSResolverConfig.objects.all()


class DNSResolverConfigBulkDeleteView(generic.BulkDeleteView):
    queryset: QuerySet[models.DNSResolverConfig] = models.DNSResolverConfig.objects.all()
    table = tables.DNSResolverConfigTable


class DnsForwardZoneView(GenericDetailView):
    queryset: QuerySet[models.DnsForwardZone] = models.DnsForwardZone.objects.all()


class DnsForwardZoneListView(generic.ObjectListView):
    queryset: QuerySet[models.DnsForwardZone] = models.DnsForwardZone.objects.all()
    table = tables.DnsForwardZoneTable
    filterset = filtersets.DnsForwardZoneFilterSet
    filterset_form = forms.DnsForwardZoneFilterForm


class DnsForwardZoneEditView(generic.ObjectEditView):
    queryset: QuerySet[models.DnsForwardZone] = models.DnsForwardZone.objects.all()
    form = forms.DnsForwardZoneForm


class DnsForwardZoneDeleteView(generic.ObjectDeleteView):
    queryset: QuerySet[models.DnsForwardZone] = models.DnsForwardZone.objects.all()


class DnsForwardZoneBulkDeleteView(generic.BulkDeleteView):
    queryset: QuerySet[models.DnsForwardZone] = models.DnsForwardZone.objects.all()
    table = tables.DnsForwardZoneTable


class SystemTunableView(GenericDetailView):
    queryset: QuerySet[models.SystemTunable] = models.SystemTunable.objects.all()


class SystemTunableListView(generic.ObjectListView):
    queryset: QuerySet[models.SystemTunable] = models.SystemTunable.objects.all()
    table = tables.SystemTunableTable
    filterset = filtersets.SystemTunableFilterSet
    filterset_form = forms.SystemTunableFilterForm


class SystemTunableEditView(generic.ObjectEditView):
    queryset: QuerySet[models.SystemTunable] = models.SystemTunable.objects.all()
    form = forms.SystemTunableForm


class SystemTunableDeleteView(generic.ObjectDeleteView):
    queryset: QuerySet[models.SystemTunable] = models.SystemTunable.objects.all()


class SystemTunableBulkDeleteView(generic.BulkDeleteView):
    queryset: QuerySet[models.SystemTunable] = models.SystemTunable.objects.all()
    table = tables.SystemTunableTable


class DynamicDNSRecordView(GenericDetailView):
    queryset: QuerySet[models.DynamicDNSRecord] = models.DynamicDNSRecord.objects.all()


class DynamicDNSRecordListView(generic.ObjectListView):
    queryset: QuerySet[models.DynamicDNSRecord] = models.DynamicDNSRecord.objects.all()
    table = tables.DynamicDNSRecordTable
    filterset = filtersets.DynamicDNSRecordFilterSet
    filterset_form = forms.DynamicDNSRecordFilterForm


class DynamicDNSRecordEditView(generic.ObjectEditView):
    queryset: QuerySet[models.DynamicDNSRecord] = models.DynamicDNSRecord.objects.all()
    form = forms.DynamicDNSRecordForm


class DynamicDNSRecordDeleteView(generic.ObjectDeleteView):
    queryset: QuerySet[models.DynamicDNSRecord] = models.DynamicDNSRecord.objects.all()


class DynamicDNSRecordBulkDeleteView(generic.BulkDeleteView):
    queryset: QuerySet[models.DynamicDNSRecord] = models.DynamicDNSRecord.objects.all()
    table = tables.DynamicDNSRecordTable


class HostMemoryConfigView(GenericDetailView):
    queryset: QuerySet[models.HostMemoryConfig] = models.HostMemoryConfig.objects.all()


class HostMemoryConfigListView(generic.ObjectListView):
    queryset: QuerySet[models.HostMemoryConfig] = models.HostMemoryConfig.objects.all()
    table = tables.HostMemoryConfigTable
    filterset = filtersets.HostMemoryConfigFilterSet
    filterset_form = forms.HostMemoryConfigFilterForm


class HostMemoryConfigEditView(generic.ObjectEditView):
    queryset: QuerySet[models.HostMemoryConfig] = models.HostMemoryConfig.objects.all()
    form = forms.HostMemoryConfigForm


class HostMemoryConfigDeleteView(generic.ObjectDeleteView):
    queryset: QuerySet[models.HostMemoryConfig] = models.HostMemoryConfig.objects.all()


class HostMemoryConfigBulkDeleteView(generic.BulkDeleteView):
    queryset: QuerySet[models.HostMemoryConfig] = models.HostMemoryConfig.objects.all()
    table = tables.HostMemoryConfigTable


class WakeOnLanConfigView(GenericDetailView):
    queryset: QuerySet[models.WakeOnLanConfig] = models.WakeOnLanConfig.objects.all()


class WakeOnLanConfigListView(generic.ObjectListView):
    queryset: QuerySet[models.WakeOnLanConfig] = models.WakeOnLanConfig.objects.all()
    table = tables.WakeOnLanConfigTable
    filterset = filtersets.WakeOnLanConfigFilterSet
    filterset_form = forms.WakeOnLanConfigFilterForm


class WakeOnLanConfigEditView(generic.ObjectEditView):
    queryset: QuerySet[models.WakeOnLanConfig] = models.WakeOnLanConfig.objects.all()
    form = forms.WakeOnLanConfigForm


class WakeOnLanConfigDeleteView(generic.ObjectDeleteView):
    queryset: QuerySet[models.WakeOnLanConfig] = models.WakeOnLanConfig.objects.all()


class WakeOnLanConfigBulkDeleteView(generic.BulkDeleteView):
    queryset: QuerySet[models.WakeOnLanConfig] = models.WakeOnLanConfig.objects.all()
    table = tables.WakeOnLanConfigTable


class WakeOnLanTargetView(GenericDetailView):
    queryset: QuerySet[models.WakeOnLanTarget] = models.WakeOnLanTarget.objects.all()


class WakeOnLanTargetListView(generic.ObjectListView):
    queryset: QuerySet[models.WakeOnLanTarget] = models.WakeOnLanTarget.objects.all()
    table = tables.WakeOnLanTargetTable
    filterset = filtersets.WakeOnLanTargetFilterSet
    filterset_form = forms.WakeOnLanTargetFilterForm


class WakeOnLanTargetEditView(generic.ObjectEditView):
    queryset: QuerySet[models.WakeOnLanTarget] = models.WakeOnLanTarget.objects.all()
    form = forms.WakeOnLanTargetForm


class WakeOnLanTargetDeleteView(generic.ObjectDeleteView):
    queryset: QuerySet[models.WakeOnLanTarget] = models.WakeOnLanTarget.objects.all()


class WakeOnLanTargetBulkDeleteView(generic.BulkDeleteView):
    queryset: QuerySet[models.WakeOnLanTarget] = models.WakeOnLanTarget.objects.all()
    table = tables.WakeOnLanTargetTable


class DeviceAccessGroupView(GenericDetailView):
    queryset: QuerySet[models.DeviceAccessGroup] = models.DeviceAccessGroup.objects.all()


class DeviceAccessGroupListView(generic.ObjectListView):
    queryset: QuerySet[models.DeviceAccessGroup] = models.DeviceAccessGroup.objects.all()
    table = tables.DeviceAccessGroupTable
    filterset = filtersets.DeviceAccessGroupFilterSet
    filterset_form = forms.DeviceAccessGroupFilterForm


class DeviceAccessGroupEditView(generic.ObjectEditView):
    queryset: QuerySet[models.DeviceAccessGroup] = models.DeviceAccessGroup.objects.all()
    form = forms.DeviceAccessGroupForm


class DeviceAccessGroupDeleteView(generic.ObjectDeleteView):
    queryset: QuerySet[models.DeviceAccessGroup] = models.DeviceAccessGroup.objects.all()


class DeviceAccessGroupBulkDeleteView(generic.BulkDeleteView):
    queryset: QuerySet[models.DeviceAccessGroup] = models.DeviceAccessGroup.objects.all()
    table = tables.DeviceAccessGroupTable


class DeviceLocalAccountView(GenericDetailView):
    queryset: QuerySet[models.DeviceLocalAccount] = models.DeviceLocalAccount.objects.all()


class DeviceLocalAccountListView(generic.ObjectListView):
    queryset: QuerySet[models.DeviceLocalAccount] = models.DeviceLocalAccount.objects.all()
    table = tables.DeviceLocalAccountTable
    filterset = filtersets.DeviceLocalAccountFilterSet
    filterset_form = forms.DeviceLocalAccountFilterForm


class DeviceLocalAccountEditView(generic.ObjectEditView):
    queryset: QuerySet[models.DeviceLocalAccount] = models.DeviceLocalAccount.objects.all()
    form = forms.DeviceLocalAccountForm


class DeviceLocalAccountDeleteView(generic.ObjectDeleteView):
    queryset: QuerySet[models.DeviceLocalAccount] = models.DeviceLocalAccount.objects.all()


class DeviceLocalAccountBulkDeleteView(generic.BulkDeleteView):
    queryset: QuerySet[models.DeviceLocalAccount] = models.DeviceLocalAccount.objects.all()
    table = tables.DeviceLocalAccountTable


class ResolverZoneView(GenericDetailView):
    queryset: QuerySet[models.ResolverZone] = models.ResolverZone.objects.all()


class ResolverZoneListView(generic.ObjectListView):
    queryset: QuerySet[models.ResolverZone] = models.ResolverZone.objects.all()
    table = tables.ResolverZoneTable
    filterset = filtersets.ResolverZoneFilterSet
    filterset_form = forms.ResolverZoneFilterForm


class ResolverZoneEditView(generic.ObjectEditView):
    queryset: QuerySet[models.ResolverZone] = models.ResolverZone.objects.all()
    form = forms.ResolverZoneForm


class ResolverZoneDeleteView(generic.ObjectDeleteView):
    queryset: QuerySet[models.ResolverZone] = models.ResolverZone.objects.all()


class ResolverZoneBulkDeleteView(generic.BulkDeleteView):
    queryset: QuerySet[models.ResolverZone] = models.ResolverZone.objects.all()
    table = tables.ResolverZoneTable


class ResolverBlocklistView(GenericDetailView):
    queryset: QuerySet[models.ResolverBlocklist] = models.ResolverBlocklist.objects.all()


class ResolverBlocklistListView(generic.ObjectListView):
    queryset: QuerySet[models.ResolverBlocklist] = models.ResolverBlocklist.objects.all()
    table = tables.ResolverBlocklistTable
    filterset = filtersets.ResolverBlocklistFilterSet
    filterset_form = forms.ResolverBlocklistFilterForm


class ResolverBlocklistEditView(generic.ObjectEditView):
    queryset: QuerySet[models.ResolverBlocklist] = models.ResolverBlocklist.objects.all()
    form = forms.ResolverBlocklistForm


class ResolverBlocklistDeleteView(generic.ObjectDeleteView):
    queryset: QuerySet[models.ResolverBlocklist] = models.ResolverBlocklist.objects.all()


class ResolverBlocklistBulkDeleteView(generic.BulkDeleteView):
    queryset: QuerySet[models.ResolverBlocklist] = models.ResolverBlocklist.objects.all()
    table = tables.ResolverBlocklistTable


class ResolverDnsblView(GenericDetailView):
    queryset: QuerySet[models.ResolverDnsbl] = models.ResolverDnsbl.objects.all()


class ResolverDnsblListView(generic.ObjectListView):
    queryset: QuerySet[models.ResolverDnsbl] = models.ResolverDnsbl.objects.all()
    table = tables.ResolverDnsblTable
    filterset = filtersets.ResolverDnsblFilterSet
    filterset_form = forms.ResolverDnsblFilterForm


class ResolverDnsblEditView(generic.ObjectEditView):
    queryset: QuerySet[models.ResolverDnsbl] = models.ResolverDnsbl.objects.all()
    form = forms.ResolverDnsblForm


class ResolverDnsblDeleteView(generic.ObjectDeleteView):
    queryset: QuerySet[models.ResolverDnsbl] = models.ResolverDnsbl.objects.all()


class ResolverDnsblBulkDeleteView(generic.BulkDeleteView):
    queryset: QuerySet[models.ResolverDnsbl] = models.ResolverDnsbl.objects.all()
    table = tables.ResolverDnsblTable


class SiteDefaultsView(GenericDetailView):
    queryset: QuerySet[models.SiteDefaults] = models.SiteDefaults.objects.all()


class SiteDefaultsListView(generic.ObjectListView):
    queryset: QuerySet[models.SiteDefaults] = models.SiteDefaults.objects.all()
    table = tables.SiteDefaultsTable
    filterset = filtersets.SiteDefaultsFilterSet
    filterset_form = forms.SiteDefaultsFilterForm


class SiteDefaultsEditView(generic.ObjectEditView):
    queryset: QuerySet[models.SiteDefaults] = models.SiteDefaults.objects.all()
    form = forms.SiteDefaultsForm


class SiteDefaultsDeleteView(generic.ObjectDeleteView):
    queryset: QuerySet[models.SiteDefaults] = models.SiteDefaults.objects.all()


class SiteDefaultsBulkDeleteView(generic.BulkDeleteView):
    queryset: QuerySet[models.SiteDefaults] = models.SiteDefaults.objects.all()
    table = tables.SiteDefaultsTable


class DnsHostAliasView(GenericDetailView):
    queryset: QuerySet[models.DnsHostAlias] = models.DnsHostAlias.objects.all()


class DnsHostAliasListView(generic.ObjectListView):
    queryset: QuerySet[models.DnsHostAlias] = models.DnsHostAlias.objects.all()
    table = tables.DnsHostAliasTable
    filterset = filtersets.DnsHostAliasFilterSet
    filterset_form = forms.DnsHostAliasFilterForm


class DnsHostAliasEditView(generic.ObjectEditView):
    queryset: QuerySet[models.DnsHostAlias] = models.DnsHostAlias.objects.all()
    form = forms.DnsHostAliasForm


class DnsHostAliasDeleteView(generic.ObjectDeleteView):
    queryset: QuerySet[models.DnsHostAlias] = models.DnsHostAlias.objects.all()


class DnsHostAliasBulkDeleteView(generic.BulkDeleteView):
    queryset: QuerySet[models.DnsHostAlias] = models.DnsHostAlias.objects.all()
    table = tables.DnsHostAliasTable


class DnsmasqHostView(GenericDetailView):
    queryset: QuerySet[models.DnsmasqHost] = models.DnsmasqHost.objects.all()


class DnsmasqHostListView(generic.ObjectListView):
    queryset: QuerySet[models.DnsmasqHost] = models.DnsmasqHost.objects.all()
    table = tables.DnsmasqHostTable
    filterset = filtersets.DnsmasqHostFilterSet
    filterset_form = forms.DnsmasqHostFilterForm


class DnsmasqHostEditView(generic.ObjectEditView):
    queryset: QuerySet[models.DnsmasqHost] = models.DnsmasqHost.objects.all()
    form = forms.DnsmasqHostForm


class DnsmasqHostDeleteView(generic.ObjectDeleteView):
    queryset: QuerySet[models.DnsmasqHost] = models.DnsmasqHost.objects.all()


class DnsmasqHostBulkDeleteView(generic.BulkDeleteView):
    queryset: QuerySet[models.DnsmasqHost] = models.DnsmasqHost.objects.all()
    table = tables.DnsmasqHostTable


class DeviceCLILineView(GenericDetailView):
    queryset: QuerySet[models.DeviceCLILine] = models.DeviceCLILine.objects.all()


class DeviceCLILineListView(generic.ObjectListView):
    queryset: QuerySet[models.DeviceCLILine] = models.DeviceCLILine.objects.all()
    table = tables.DeviceCLILineTable
    filterset = filtersets.DeviceCLILineFilterSet
    filterset_form = forms.DeviceCLILineFilterForm


class DeviceCLILineEditView(generic.ObjectEditView):
    queryset: QuerySet[models.DeviceCLILine] = models.DeviceCLILine.objects.all()
    form = forms.DeviceCLILineForm


class DeviceCLILineDeleteView(generic.ObjectDeleteView):
    queryset: QuerySet[models.DeviceCLILine] = models.DeviceCLILine.objects.all()


class DeviceCLILineBulkDeleteView(generic.BulkDeleteView):
    queryset: QuerySet[models.DeviceCLILine] = models.DeviceCLILine.objects.all()
    table = tables.DeviceCLILineTable
