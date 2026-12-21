# SPDX-License-Identifier: AGPL-3.0-or-later
"""Global search: NetBox's search box finds these records by name first, then by their other text."""

from __future__ import annotations

from netbox.search import SearchIndex

from .models import (
    DeviceAccessGroup,
    DeviceCLILine,
    DeviceLocalAccount,
    DnsForwardZone,
    DnsHostAlias,
    DnsmasqHost,
    DynamicDNSRecord,
    NTPServer,
    ResolverBlocklist,
    ResolverZone,
    SNMPCommunity,
    SNMPTrapTarget,
    SyslogServer,
    SystemConfig,
    SystemTunable,
)


class DeviceAccessGroupIndex(SearchIndex):
    model = DeviceAccessGroup
    fields: tuple[tuple[str, int], ...] = (("name", 100), ("description", 500))
    display_attrs: tuple[str, ...] = ("description",)


class DeviceCLILineIndex(SearchIndex):
    model = DeviceCLILine
    fields: tuple[tuple[str, int], ...] = (("line", 100), ("description", 500))
    display_attrs: tuple[str, ...] = ("description",)


class DeviceLocalAccountIndex(SearchIndex):
    model = DeviceLocalAccount
    fields: tuple[tuple[str, int], ...] = (("name", 100), ("description", 500))
    display_attrs: tuple[str, ...] = ("description",)


class DnsForwardZoneIndex(SearchIndex):
    model = DnsForwardZone
    fields: tuple[tuple[str, int], ...] = (("domain", 100), ("server", 150), ("description", 500))
    display_attrs: tuple[str, ...] = ("description",)


class DnsHostAliasIndex(SearchIndex):
    model = DnsHostAlias
    fields: tuple[tuple[str, int], ...] = (("hostname", 100), ("target", 150), ("description", 500))
    display_attrs: tuple[str, ...] = ("description",)


class DnsmasqHostIndex(SearchIndex):
    model = DnsmasqHost
    fields: tuple[tuple[str, int], ...] = (("hostname", 100), ("ip_address", 150), ("description", 500))
    display_attrs: tuple[str, ...] = ("description",)


class DynamicDNSRecordIndex(SearchIndex):
    model = DynamicDNSRecord
    fields: tuple[tuple[str, int], ...] = (("fqdn", 100),)
    display_attrs: tuple[str, ...] = ()


class NTPServerIndex(SearchIndex):
    model = NTPServer
    fields: tuple[tuple[str, int], ...] = (("host", 100),)
    display_attrs: tuple[str, ...] = ()


class ResolverBlocklistIndex(SearchIndex):
    model = ResolverBlocklist
    fields: tuple[tuple[str, int], ...] = (("name", 100), ("description", 500))
    display_attrs: tuple[str, ...] = ("description",)


class ResolverZoneIndex(SearchIndex):
    model = ResolverZone
    fields: tuple[tuple[str, int], ...] = (("description", 500),)
    display_attrs: tuple[str, ...] = ("description",)


class SNMPCommunityIndex(SearchIndex):
    model = SNMPCommunity
    fields: tuple[tuple[str, int], ...] = (("name", 100),)
    display_attrs: tuple[str, ...] = ()


class SNMPTrapTargetIndex(SearchIndex):
    model = SNMPTrapTarget
    fields: tuple[tuple[str, int], ...] = (("target", 150),)
    display_attrs: tuple[str, ...] = ()


class SyslogServerIndex(SearchIndex):
    model = SyslogServer
    fields: tuple[tuple[str, int], ...] = (("host", 100),)
    display_attrs: tuple[str, ...] = ()


class SystemConfigIndex(SearchIndex):
    model = SystemConfig
    fields: tuple[tuple[str, int], ...] = (("fqdn", 100),)
    display_attrs: tuple[str, ...] = ()


class SystemTunableIndex(SearchIndex):
    model = SystemTunable
    fields: tuple[tuple[str, int], ...] = (("name", 100), ("description", 500))
    display_attrs: tuple[str, ...] = ("description",)


indexes: tuple[type[SearchIndex], ...] = (
    DeviceAccessGroupIndex,
    DeviceCLILineIndex,
    DeviceLocalAccountIndex,
    DnsForwardZoneIndex,
    DnsHostAliasIndex,
    DnsmasqHostIndex,
    DynamicDNSRecordIndex,
    NTPServerIndex,
    ResolverBlocklistIndex,
    ResolverZoneIndex,
    SNMPCommunityIndex,
    SNMPTrapTargetIndex,
    SyslogServerIndex,
    SystemConfigIndex,
    SystemTunableIndex,
)
