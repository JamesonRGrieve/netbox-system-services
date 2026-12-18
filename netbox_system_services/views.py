# SPDX-License-Identifier: AGPL-3.0-or-later
from netbox.views import generic

from . import filtersets, forms, models, tables
from .detail import GenericDetailView


class SystemConfigView(GenericDetailView):
    queryset = models.SystemConfig.objects.all()


class SystemConfigListView(generic.ObjectListView):
    queryset = models.SystemConfig.objects.all()
    table = tables.SystemConfigTable
    filterset = filtersets.SystemConfigFilterSet
    filterset_form = forms.SystemConfigFilterForm


class SystemConfigEditView(generic.ObjectEditView):
    queryset = models.SystemConfig.objects.all()
    form = forms.SystemConfigForm


class SystemConfigDeleteView(generic.ObjectDeleteView):
    queryset = models.SystemConfig.objects.all()


class SystemConfigBulkDeleteView(generic.BulkDeleteView):
    queryset = models.SystemConfig.objects.all()
    table = tables.SystemConfigTable


class SNMPConfigView(GenericDetailView):
    queryset = models.SNMPConfig.objects.all()


class SNMPConfigListView(generic.ObjectListView):
    queryset = models.SNMPConfig.objects.all()
    table = tables.SNMPConfigTable
    filterset = filtersets.SNMPConfigFilterSet
    filterset_form = forms.SNMPConfigFilterForm


class SNMPConfigEditView(generic.ObjectEditView):
    queryset = models.SNMPConfig.objects.all()
    form = forms.SNMPConfigForm


class SNMPConfigDeleteView(generic.ObjectDeleteView):
    queryset = models.SNMPConfig.objects.all()


class SNMPConfigBulkDeleteView(generic.BulkDeleteView):
    queryset = models.SNMPConfig.objects.all()
    table = tables.SNMPConfigTable


class SNMPCommunityView(GenericDetailView):
    queryset = models.SNMPCommunity.objects.all()


class SNMPCommunityListView(generic.ObjectListView):
    queryset = models.SNMPCommunity.objects.all()
    table = tables.SNMPCommunityTable
    filterset = filtersets.SNMPCommunityFilterSet
    filterset_form = forms.SNMPCommunityFilterForm


class SNMPCommunityEditView(generic.ObjectEditView):
    queryset = models.SNMPCommunity.objects.all()
    form = forms.SNMPCommunityForm


class SNMPCommunityDeleteView(generic.ObjectDeleteView):
    queryset = models.SNMPCommunity.objects.all()


class SNMPCommunityBulkDeleteView(generic.BulkDeleteView):
    queryset = models.SNMPCommunity.objects.all()
    table = tables.SNMPCommunityTable


class SNMPTrapTargetView(GenericDetailView):
    queryset = models.SNMPTrapTarget.objects.all()


class SNMPTrapTargetListView(generic.ObjectListView):
    queryset = models.SNMPTrapTarget.objects.all()
    table = tables.SNMPTrapTargetTable
    filterset = filtersets.SNMPTrapTargetFilterSet
    filterset_form = forms.SNMPTrapTargetFilterForm


class SNMPTrapTargetEditView(generic.ObjectEditView):
    queryset = models.SNMPTrapTarget.objects.all()
    form = forms.SNMPTrapTargetForm


class SNMPTrapTargetDeleteView(generic.ObjectDeleteView):
    queryset = models.SNMPTrapTarget.objects.all()


class SNMPTrapTargetBulkDeleteView(generic.BulkDeleteView):
    queryset = models.SNMPTrapTarget.objects.all()
    table = tables.SNMPTrapTargetTable


class SyslogConfigView(GenericDetailView):
    queryset = models.SyslogConfig.objects.all()


class SyslogConfigListView(generic.ObjectListView):
    queryset = models.SyslogConfig.objects.all()
    table = tables.SyslogConfigTable
    filterset = filtersets.SyslogConfigFilterSet
    filterset_form = forms.SyslogConfigFilterForm


class SyslogConfigEditView(generic.ObjectEditView):
    queryset = models.SyslogConfig.objects.all()
    form = forms.SyslogConfigForm


class SyslogConfigDeleteView(generic.ObjectDeleteView):
    queryset = models.SyslogConfig.objects.all()


class SyslogConfigBulkDeleteView(generic.BulkDeleteView):
    queryset = models.SyslogConfig.objects.all()
    table = tables.SyslogConfigTable


class SyslogServerView(GenericDetailView):
    queryset = models.SyslogServer.objects.all()


class SyslogServerListView(generic.ObjectListView):
    queryset = models.SyslogServer.objects.all()
    table = tables.SyslogServerTable
    filterset = filtersets.SyslogServerFilterSet
    filterset_form = forms.SyslogServerFilterForm


class SyslogServerEditView(generic.ObjectEditView):
    queryset = models.SyslogServer.objects.all()
    form = forms.SyslogServerForm


class SyslogServerDeleteView(generic.ObjectDeleteView):
    queryset = models.SyslogServer.objects.all()


class SyslogServerBulkDeleteView(generic.BulkDeleteView):
    queryset = models.SyslogServer.objects.all()
    table = tables.SyslogServerTable


class NTPConfigView(GenericDetailView):
    queryset = models.NTPConfig.objects.all()


class NTPConfigListView(generic.ObjectListView):
    queryset = models.NTPConfig.objects.all()
    table = tables.NTPConfigTable
    filterset = filtersets.NTPConfigFilterSet
    filterset_form = forms.NTPConfigFilterForm


class NTPConfigEditView(generic.ObjectEditView):
    queryset = models.NTPConfig.objects.all()
    form = forms.NTPConfigForm


class NTPConfigDeleteView(generic.ObjectDeleteView):
    queryset = models.NTPConfig.objects.all()


class NTPConfigBulkDeleteView(generic.BulkDeleteView):
    queryset = models.NTPConfig.objects.all()
    table = tables.NTPConfigTable


class NTPServerView(GenericDetailView):
    queryset = models.NTPServer.objects.all()


class NTPServerListView(generic.ObjectListView):
    queryset = models.NTPServer.objects.all()
    table = tables.NTPServerTable
    filterset = filtersets.NTPServerFilterSet
    filterset_form = forms.NTPServerFilterForm


class NTPServerEditView(generic.ObjectEditView):
    queryset = models.NTPServer.objects.all()
    form = forms.NTPServerForm


class NTPServerDeleteView(generic.ObjectDeleteView):
    queryset = models.NTPServer.objects.all()


class NTPServerBulkDeleteView(generic.BulkDeleteView):
    queryset = models.NTPServer.objects.all()
    table = tables.NTPServerTable


class DNSResolverConfigView(GenericDetailView):
    queryset = models.DNSResolverConfig.objects.all()


class DNSResolverConfigListView(generic.ObjectListView):
    queryset = models.DNSResolverConfig.objects.all()
    table = tables.DNSResolverConfigTable
    filterset = filtersets.DNSResolverConfigFilterSet
    filterset_form = forms.DNSResolverConfigFilterForm


class DNSResolverConfigEditView(generic.ObjectEditView):
    queryset = models.DNSResolverConfig.objects.all()
    form = forms.DNSResolverConfigForm


class DNSResolverConfigDeleteView(generic.ObjectDeleteView):
    queryset = models.DNSResolverConfig.objects.all()


class DNSResolverConfigBulkDeleteView(generic.BulkDeleteView):
    queryset = models.DNSResolverConfig.objects.all()
    table = tables.DNSResolverConfigTable


class DnsForwardZoneView(GenericDetailView):
    queryset = models.DnsForwardZone.objects.all()


class DnsForwardZoneListView(generic.ObjectListView):
    queryset = models.DnsForwardZone.objects.all()
    table = tables.DnsForwardZoneTable
    filterset = filtersets.DnsForwardZoneFilterSet
    filterset_form = forms.DnsForwardZoneFilterForm


class DnsForwardZoneEditView(generic.ObjectEditView):
    queryset = models.DnsForwardZone.objects.all()
    form = forms.DnsForwardZoneForm


class DnsForwardZoneDeleteView(generic.ObjectDeleteView):
    queryset = models.DnsForwardZone.objects.all()


class DnsForwardZoneBulkDeleteView(generic.BulkDeleteView):
    queryset = models.DnsForwardZone.objects.all()
    table = tables.DnsForwardZoneTable


class SystemTunableView(GenericDetailView):
    queryset = models.SystemTunable.objects.all()


class SystemTunableListView(generic.ObjectListView):
    queryset = models.SystemTunable.objects.all()
    table = tables.SystemTunableTable
    filterset = filtersets.SystemTunableFilterSet
    filterset_form = forms.SystemTunableFilterForm


class SystemTunableEditView(generic.ObjectEditView):
    queryset = models.SystemTunable.objects.all()
    form = forms.SystemTunableForm


class SystemTunableDeleteView(generic.ObjectDeleteView):
    queryset = models.SystemTunable.objects.all()


class SystemTunableBulkDeleteView(generic.BulkDeleteView):
    queryset = models.SystemTunable.objects.all()
    table = tables.SystemTunableTable


class DynamicDNSRecordView(GenericDetailView):
    queryset = models.DynamicDNSRecord.objects.all()


class DynamicDNSRecordListView(generic.ObjectListView):
    queryset = models.DynamicDNSRecord.objects.all()
    table = tables.DynamicDNSRecordTable
    filterset = filtersets.DynamicDNSRecordFilterSet
    filterset_form = forms.DynamicDNSRecordFilterForm


class DynamicDNSRecordEditView(generic.ObjectEditView):
    queryset = models.DynamicDNSRecord.objects.all()
    form = forms.DynamicDNSRecordForm


class DynamicDNSRecordDeleteView(generic.ObjectDeleteView):
    queryset = models.DynamicDNSRecord.objects.all()


class DynamicDNSRecordBulkDeleteView(generic.BulkDeleteView):
    queryset = models.DynamicDNSRecord.objects.all()
    table = tables.DynamicDNSRecordTable


class HostMemoryConfigView(GenericDetailView):
    queryset = models.HostMemoryConfig.objects.all()


class HostMemoryConfigListView(generic.ObjectListView):
    queryset = models.HostMemoryConfig.objects.all()
    table = tables.HostMemoryConfigTable
    filterset = filtersets.HostMemoryConfigFilterSet
    filterset_form = forms.HostMemoryConfigFilterForm


class HostMemoryConfigEditView(generic.ObjectEditView):
    queryset = models.HostMemoryConfig.objects.all()
    form = forms.HostMemoryConfigForm


class HostMemoryConfigDeleteView(generic.ObjectDeleteView):
    queryset = models.HostMemoryConfig.objects.all()


class HostMemoryConfigBulkDeleteView(generic.BulkDeleteView):
    queryset = models.HostMemoryConfig.objects.all()
    table = tables.HostMemoryConfigTable


class WakeOnLanConfigView(GenericDetailView):
    queryset = models.WakeOnLanConfig.objects.all()


class WakeOnLanConfigListView(generic.ObjectListView):
    queryset = models.WakeOnLanConfig.objects.all()
    table = tables.WakeOnLanConfigTable
    filterset = filtersets.WakeOnLanConfigFilterSet
    filterset_form = forms.WakeOnLanConfigFilterForm


class WakeOnLanConfigEditView(generic.ObjectEditView):
    queryset = models.WakeOnLanConfig.objects.all()
    form = forms.WakeOnLanConfigForm


class WakeOnLanConfigDeleteView(generic.ObjectDeleteView):
    queryset = models.WakeOnLanConfig.objects.all()


class WakeOnLanConfigBulkDeleteView(generic.BulkDeleteView):
    queryset = models.WakeOnLanConfig.objects.all()
    table = tables.WakeOnLanConfigTable


class WakeOnLanTargetView(GenericDetailView):
    queryset = models.WakeOnLanTarget.objects.all()


class WakeOnLanTargetListView(generic.ObjectListView):
    queryset = models.WakeOnLanTarget.objects.all()
    table = tables.WakeOnLanTargetTable
    filterset = filtersets.WakeOnLanTargetFilterSet
    filterset_form = forms.WakeOnLanTargetFilterForm


class WakeOnLanTargetEditView(generic.ObjectEditView):
    queryset = models.WakeOnLanTarget.objects.all()
    form = forms.WakeOnLanTargetForm


class WakeOnLanTargetDeleteView(generic.ObjectDeleteView):
    queryset = models.WakeOnLanTarget.objects.all()


class WakeOnLanTargetBulkDeleteView(generic.BulkDeleteView):
    queryset = models.WakeOnLanTarget.objects.all()
    table = tables.WakeOnLanTargetTable


class DeviceAccessGroupView(GenericDetailView):
    queryset = models.DeviceAccessGroup.objects.all()


class DeviceAccessGroupListView(generic.ObjectListView):
    queryset = models.DeviceAccessGroup.objects.all()
    table = tables.DeviceAccessGroupTable
    filterset = filtersets.DeviceAccessGroupFilterSet
    filterset_form = forms.DeviceAccessGroupFilterForm


class DeviceAccessGroupEditView(generic.ObjectEditView):
    queryset = models.DeviceAccessGroup.objects.all()
    form = forms.DeviceAccessGroupForm


class DeviceAccessGroupDeleteView(generic.ObjectDeleteView):
    queryset = models.DeviceAccessGroup.objects.all()


class DeviceAccessGroupBulkDeleteView(generic.BulkDeleteView):
    queryset = models.DeviceAccessGroup.objects.all()
    table = tables.DeviceAccessGroupTable


class DeviceLocalAccountView(GenericDetailView):
    queryset = models.DeviceLocalAccount.objects.all()


class DeviceLocalAccountListView(generic.ObjectListView):
    queryset = models.DeviceLocalAccount.objects.all()
    table = tables.DeviceLocalAccountTable
    filterset = filtersets.DeviceLocalAccountFilterSet
    filterset_form = forms.DeviceLocalAccountFilterForm


class DeviceLocalAccountEditView(generic.ObjectEditView):
    queryset = models.DeviceLocalAccount.objects.all()
    form = forms.DeviceLocalAccountForm


class DeviceLocalAccountDeleteView(generic.ObjectDeleteView):
    queryset = models.DeviceLocalAccount.objects.all()


class DeviceLocalAccountBulkDeleteView(generic.BulkDeleteView):
    queryset = models.DeviceLocalAccount.objects.all()
    table = tables.DeviceLocalAccountTable


class ResolverZoneView(GenericDetailView):
    queryset = models.ResolverZone.objects.all()


class ResolverZoneListView(generic.ObjectListView):
    queryset = models.ResolverZone.objects.all()
    table = tables.ResolverZoneTable
    filterset = filtersets.ResolverZoneFilterSet
    filterset_form = forms.ResolverZoneFilterForm


class ResolverZoneEditView(generic.ObjectEditView):
    queryset = models.ResolverZone.objects.all()
    form = forms.ResolverZoneForm


class ResolverZoneDeleteView(generic.ObjectDeleteView):
    queryset = models.ResolverZone.objects.all()


class ResolverZoneBulkDeleteView(generic.BulkDeleteView):
    queryset = models.ResolverZone.objects.all()
    table = tables.ResolverZoneTable


class ResolverBlocklistView(GenericDetailView):
    queryset = models.ResolverBlocklist.objects.all()


class ResolverBlocklistListView(generic.ObjectListView):
    queryset = models.ResolverBlocklist.objects.all()
    table = tables.ResolverBlocklistTable
    filterset = filtersets.ResolverBlocklistFilterSet
    filterset_form = forms.ResolverBlocklistFilterForm


class ResolverBlocklistEditView(generic.ObjectEditView):
    queryset = models.ResolverBlocklist.objects.all()
    form = forms.ResolverBlocklistForm


class ResolverBlocklistDeleteView(generic.ObjectDeleteView):
    queryset = models.ResolverBlocklist.objects.all()


class ResolverBlocklistBulkDeleteView(generic.BulkDeleteView):
    queryset = models.ResolverBlocklist.objects.all()
    table = tables.ResolverBlocklistTable


class ResolverDnsblView(GenericDetailView):
    queryset = models.ResolverDnsbl.objects.all()


class ResolverDnsblListView(generic.ObjectListView):
    queryset = models.ResolverDnsbl.objects.all()
    table = tables.ResolverDnsblTable
    filterset = filtersets.ResolverDnsblFilterSet
    filterset_form = forms.ResolverDnsblFilterForm


class ResolverDnsblEditView(generic.ObjectEditView):
    queryset = models.ResolverDnsbl.objects.all()
    form = forms.ResolverDnsblForm


class ResolverDnsblDeleteView(generic.ObjectDeleteView):
    queryset = models.ResolverDnsbl.objects.all()


class ResolverDnsblBulkDeleteView(generic.BulkDeleteView):
    queryset = models.ResolverDnsbl.objects.all()
    table = tables.ResolverDnsblTable


class SiteDefaultsView(GenericDetailView):
    queryset = models.SiteDefaults.objects.all()


class SiteDefaultsListView(generic.ObjectListView):
    queryset = models.SiteDefaults.objects.all()
    table = tables.SiteDefaultsTable
    filterset = filtersets.SiteDefaultsFilterSet
    filterset_form = forms.SiteDefaultsFilterForm


class SiteDefaultsEditView(generic.ObjectEditView):
    queryset = models.SiteDefaults.objects.all()
    form = forms.SiteDefaultsForm


class SiteDefaultsDeleteView(generic.ObjectDeleteView):
    queryset = models.SiteDefaults.objects.all()


class SiteDefaultsBulkDeleteView(generic.BulkDeleteView):
    queryset = models.SiteDefaults.objects.all()
    table = tables.SiteDefaultsTable
