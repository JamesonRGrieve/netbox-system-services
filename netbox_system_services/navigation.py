# SPDX-License-Identifier: AGPL-3.0-or-later
from __future__ import annotations

from netbox.plugins import PluginMenu, PluginMenuButton, PluginMenuItem

from .menuperms import guarded


def _item(model: str, label: str) -> PluginMenuItem:
    return PluginMenuItem(
        link=f"plugins:netbox_system_services:{model}_list",
        link_text=label,
        buttons=[PluginMenuButton(f"plugins:netbox_system_services:{model}_add", "Add", "mdi mdi-plus-thick")],
    )


menu: PluginMenu = PluginMenu(
    label="System Services",
    groups=(
        (
            "System",
            (
                _item("systemconfig", "System Config"),
                _item("hostmemoryconfig", "Host Memory Config"),
                _item("devicecliline", "Device CLI Lines"),
                _item("wakeonlanconfig", "Wake-on-LAN Config"),
                _item("wakeonlantarget", "Wake-on-LAN Targets"),
            ),
        ),
        (
            "SNMP",
            (
                _item("snmpconfig", "SNMP Config"),
                _item("snmpcommunity", "SNMP Communities"),
                _item("snmptraptarget", "SNMP Trap Targets"),
            ),
        ),
        (
            "Syslog",
            (_item("syslogconfig", "Syslog Config"), _item("syslogserver", "Syslog Servers")),
        ),
        ("NTP", (_item("ntpconfig", "NTP Config"), _item("ntpserver", "NTP Servers"))),
        (
            "DNS",
            (
                _item("dnsresolverconfig", "DNS Resolver Config"),
                _item("dnsforwardzone", "DNS Forward Zones"),
                _item("dynamicdnsrecord", "Dynamic DNS Records"),
                _item("resolverzone", "Resolver Zones"),
                _item("resolverblocklist", "Resolver Blocklists"),
                _item("resolverdnsbl", "Resolver DNSBL"),
                _item("dnshostalias", "DNS Host Aliases"),
                _item("dnsmasqhost", "Dnsmasq Hosts"),
            ),
        ),
        ("Site Defaults", (_item("sitedefaults", "Site Defaults"),)),
        ("System Tunables", (_item("systemtunable", "System Tunables"),)),
        (
            "Access",
            (
                _item("deviceaccessgroup", "Device Access Groups"),
                _item("devicelocalaccount", "Device Local Accounts"),
            ),
        ),
    ),
    icon_class="mdi mdi-cog-transfer",
)
menu = guarded(menu)
