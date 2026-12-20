# SPDX-License-Identifier: AGPL-3.0-or-later
"""Native management-plane service models for a network device. Each feature is a per-device
singleton config (``OneToOneField`` to ``dcim.Device``) plus child rows where the data repeats
(communities, trap targets, syslog/NTP servers). Every field is a real column → these map 1:1
to the ``config_context`` keys being retired, with zero loss.

SECRET POLICY: SNMP community strings and trap-target credentials are NEVER stored here. The
community/trap models keep only a *logical name/ref* that keys the actual secret in OpenBao.
"""

from __future__ import annotations

import re
from collections.abc import Collection, Iterable
from typing import Any, ClassVar

from django.contrib.postgres.fields import ArrayField
from django.core.exceptions import ValidationError
from django.core.validators import MaxValueValidator, MinValueValidator, RegexValidator
from django.db import models
from django.urls import reverse
from extras.managers import NetBoxTaggableManager
from netbox.models import NetBoxModel
from taggit.managers import TaggableManager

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


class SystemConfig(NetBoxModel):
    """Per-device system identity and management-plane SSH/network config."""

    device: models.OneToOneField[Any] = models.OneToOneField(
        "dcim.Device", on_delete=models.CASCADE, related_name="system_config"
    )
    fqdn: models.CharField[str] = models.CharField(
        max_length=255,
        blank=True,
        help_text="Fully qualified domain name. The leftmost label is the system hostname; "
        "the remainder is the domain. When blank, device.name is used as hostname "
        "with no domain. Decoupled from device.name so Bao secret paths "
        "(keyed on device.name) remain stable.",
    )
    default_gateway: models.GenericIPAddressField[str | None] = models.GenericIPAddressField(
        null=True, blank=True, help_text="Management-plane default gateway IP."
    )
    location: models.CharField[str] = models.CharField(max_length=255, blank=True, help_text="SNMP sysLocation.")
    contact: models.CharField[str] = models.CharField(max_length=255, blank=True, help_text="SNMP sysContact.")
    ssh_port: models.PositiveIntegerField[int] = models.PositiveIntegerField(default=22, help_text="SSHd listen port.")
    ssh_password_auth: models.BooleanField[bool] = models.BooleanField(
        default=True, help_text="Allow SSH password authentication."
    )
    ssh_allow_users: ArrayField[list[str]] = ArrayField(
        models.CharField(max_length=128),
        default=list,
        blank=True,
        help_text="SSHd AllowUsers list (empty = unrestricted).",
    )
    ssh_proxy_host: models.CharField[str] = models.CharField(
        max_length=255, blank=True, help_text="SSH ProxyJump host (empty = direct connection)."
    )
    ssh_proxy_port: models.PositiveIntegerField[int] = models.PositiveIntegerField(
        default=22, help_text="SSH ProxyJump port."
    )
    ssh_proxy_user: models.CharField[str] = models.CharField(
        max_length=128, blank=True, help_text="SSH ProxyJump user."
    )
    ssh_proxy_identity: models.CharField[str] = models.CharField(
        max_length=255, blank=True, help_text="OpenBao KV path for the ProxyJump private key."
    )

    # --- Management reach (supersedes the ssh_host/ssh_user/ssh_identity custom fields) ---
    ssh_host: models.CharField[str] = models.CharField(
        max_length=255,
        blank=True,
        help_text="Address SSHd is reached at, when that is NOT the device's primary_ip4. "
        "OPNsense binds sshd to a different interface than its API, so the two differ. "
        "Blank = use primary_ip4.",
    )
    ssh_user: models.CharField[str] = models.CharField(
        max_length=128, blank=True, help_text="SSH user for management. Blank = root."
    )
    ssh_identity: models.CharField[str] = models.CharField(
        max_length=255,
        blank=True,
        help_text="OpenBao KV path for this device's own SSH private key. A reference, never the "
        "key. Blank = the shared runner identity.",
    )
    login_banner: models.TextField[str] = models.TextField(
        blank=True, help_text="Pre-login banner text (/etc/issue.net or the platform equivalent)."
    )

    # --- Subsystem management toggles: what the pipeline is allowed to rewrite ---
    # Each one exists because an ADOPTED device must not have that subsystem reset to the
    # fleet baseline on its first converge. They are opt-OUT (default true) except where
    # enabling would rewrite a live box, which is why manage_interface_baseline defaults false.
    manage_interface_baseline: models.BooleanField[bool] = models.BooleanField(
        default=False,
        help_text="Rewrite the WAN/MGMT/LAN interface baseline. FALSE for any already-deployed "
        "multi-VLAN box: enabling it re-runs a 3-NIC bringup over live assignments.",
    )
    manage_base_lan: models.BooleanField[bool] = models.BooleanField(
        default=False, help_text="Manage the untagged base LAN section on the trunk parent."
    )
    manage_lan: models.BooleanField[bool] = models.BooleanField(default=True, help_text="Manage LAN interface config.")
    manage_timezone: models.BooleanField[bool] = models.BooleanField(
        default=True, help_text="Manage the system timezone."
    )
    manage_reconcile: models.BooleanField[bool] = models.BooleanField(
        default=True,
        help_text="Emit the unconditional per-converge service reload. FALSE where the mgmt user "
        "cannot run it (e.g. an ubus login lacking the file.exec ACL); core CRUD still "
        "reloads on write.",
    )
    manage_plugin_aliases: models.BooleanField[bool] = models.BooleanField(
        default=True, help_text="Manage firewall aliases owned by the plugin layer."
    )

    # --- Platform quirks ---
    wan_proto: models.CharField[str] = models.CharField(
        max_length=32, blank=True, help_text="WAN addressing protocol (dhcp, static, pppoe...)."
    )
    lan_if: models.CharField[str] = models.CharField(
        max_length=64, blank=True, help_text="Physical interface carrying the LAN role."
    )
    vlan_trunk: models.CharField[str] = models.CharField(
        max_length=64, blank=True, help_text="Physical parent the VLAN sub-interfaces trunk over (e.g. re0)."
    )
    vlanif_pfstyle: models.BooleanField[bool] = models.BooleanField(
        default=False, help_text="Name VLAN interfaces the pfSense way rather than the OPNsense way."
    )
    openwrt_native_dsa: models.BooleanField[bool] = models.BooleanField(
        default=False, help_text="Device uses the native DSA bridge-VLAN model rather than legacy swconfig."
    )
    openwrt_network_reload: models.BooleanField[bool] = models.BooleanField(
        default=True,
        help_text="Allow a full `network` reload. A reload re-applies any reset='1' stanza, so it "
        "can bounce the whole switch — off for boxes where that is unacceptable.",
    )
    dhcp_engine: models.CharField[str] = models.CharField(
        max_length=32, blank=True, help_text="DHCP server implementation (dnsmasq, kea, isc)."
    )
    haproxy_setpath_separate_type: models.BooleanField[bool] = models.BooleanField(
        default=False,
        help_text="This HAProxy build needs set-path and set-header as SEPARATE actions rather "
        "than one combined action.",
    )

    # --- Configuration history ---
    config_history_count: models.PositiveIntegerField[int | None] = models.PositiveIntegerField(
        null=True,
        blank=True,
        validators=[MinValueValidator(1)],
        help_text="Configuration revisions the device keeps (OPNsense <system><backupcount>). "
        "Blank = leave the device default (100 on OPNsense). 0 is rejected: OPNsense "
        "would delete every saved revision.",
    )

    # --- Transceivers ---
    allow_unsupported_transceiver: models.BooleanField[bool] = models.BooleanField(
        default=False,
        help_text="Let the switch bring up third-party optics/DACs it does not recognise "
        "(AOS-S `allow-unsupported-transceiver`). False = the switch default.",
    )

    class Meta:
        ordering: ClassVar[list[str]] = ["device"]
        verbose_name = "System Config"

    def __str__(self) -> str:
        return f"System: {self.device}"

    def get_absolute_url(self) -> str:
        return reverse("plugins:netbox_system_services:systemconfig", args=[self.pk])


class SNMPConfig(NetBoxModel):
    """Per-device SNMP agent. ``sysContact``/``sysLocation`` are read from
    :class:`SystemConfig` (not duplicated here); this holds only the agent's own toggles."""

    device: models.OneToOneField[Any] = models.OneToOneField(
        "dcim.Device", on_delete=models.CASCADE, related_name="snmp_config"
    )
    enabled: models.BooleanField[bool] = models.BooleanField(default=True)
    listen_interface: models.CharField[str] = models.CharField(
        max_length=128, blank=True, help_text="Interface the SNMP agent binds to (blank = all)."
    )

    class Meta:
        ordering: ClassVar[list[str]] = ["device"]
        verbose_name = "SNMP Config"

    def __str__(self) -> str:
        return f"SNMP: {self.device}"

    def get_absolute_url(self) -> str:
        return reverse("plugins:netbox_system_services:snmpconfig", args=[self.pk])


class SNMPCommunity(NetBoxModel):
    """An SNMP community on a device. ``name`` is a LOGICAL key, never the secret string:
    the actual community string lives in OpenBao keyed by ``name``."""

    snmp_config: models.ForeignKey[SNMPConfig] = models.ForeignKey(
        SNMPConfig, on_delete=models.CASCADE, related_name="communities"
    )
    name: models.CharField[str] = models.CharField(
        max_length=128, help_text="Logical community key (OpenBao lookup key — NOT the secret)."
    )
    access: models.CharField[str] = models.CharField(
        max_length=2, choices=SNMPAccessChoices, default=SNMPAccessChoices.RO
    )
    restricted: models.BooleanField[bool] = models.BooleanField(
        default=False, help_text="Access restricted to a source ACL / host list."
    )

    class Meta:
        ordering: ClassVar[list[str]] = ["snmp_config", "name"]
        verbose_name = "SNMP Community"
        verbose_name_plural = "SNMP Communities"
        constraints: ClassVar[tuple[models.UniqueConstraint, ...]] = (
            models.UniqueConstraint(
                fields=["snmp_config", "name"],
                name="netbox_system_services_snmpcommunity_unique_config_name",
            ),
        )

    def __str__(self) -> str:
        return f"{self.snmp_config.device}: {self.name} ({self.access})"

    def get_absolute_url(self) -> str:
        return reverse("plugins:netbox_system_services:snmpcommunity", args=[self.pk])

    def get_access_color(self) -> str | None:
        return SNMPAccessChoices.colors.get(self.access)


class SNMPTrapTarget(NetBoxModel):
    """An SNMP trap/notification receiver. ``community_ref`` is an OpenBao lookup key, NOT the
    secret community string."""

    snmp_config: models.ForeignKey[SNMPConfig] = models.ForeignKey(
        SNMPConfig, on_delete=models.CASCADE, related_name="trap_targets"
    )
    target: models.GenericIPAddressField[str] = models.GenericIPAddressField(help_text="Trap receiver IP.")
    port: models.PositiveIntegerField[int] = models.PositiveIntegerField(default=162)
    version: models.CharField[str] = models.CharField(
        max_length=4, choices=SNMPVersionChoices, default=SNMPVersionChoices.V2C
    )
    community_ref: models.CharField[str] = models.CharField(
        max_length=128, blank=True, help_text="OpenBao key for the trap community (NOT the secret)."
    )

    class Meta:
        ordering: ClassVar[list[str]] = ["snmp_config", "target", "port"]
        verbose_name = "SNMP Trap Target"

    def __str__(self) -> str:
        return f"{self.snmp_config.device}: trap → {self.target}:{self.port}"

    def get_absolute_url(self) -> str:
        return reverse("plugins:netbox_system_services:snmptraptarget", args=[self.pk])


class SyslogConfig(NetBoxModel):
    """Per-device syslog policy: minimum severity, facility, and local retention."""

    device: models.OneToOneField[Any] = models.OneToOneField(
        "dcim.Device", on_delete=models.CASCADE, related_name="syslog_config"
    )
    severity: models.CharField[str] = models.CharField(
        max_length=8, choices=SyslogSeverityChoices, default=SyslogSeverityChoices.INFO
    )
    facility: models.CharField[str] = models.CharField(
        max_length=8, choices=SyslogFacilityChoices, default=SyslogFacilityChoices.USER
    )
    retention_days: models.PositiveIntegerField[int] = models.PositiveIntegerField(
        default=7, help_text="Local log retention (days)."
    )
    filter_string: models.TextField[str] = models.TextField(
        blank=True, help_text="Syslog filter expression (platform-specific, e.g. rsyslog property-based filter)."
    )

    class Meta:
        ordering: ClassVar[list[str]] = ["device"]
        verbose_name = "Syslog Config"

    def __str__(self) -> str:
        return f"Syslog: {self.device}"

    def get_absolute_url(self) -> str:
        return reverse("plugins:netbox_system_services:syslogconfig", args=[self.pk])

    def get_severity_color(self) -> str | None:
        return SyslogSeverityChoices.colors.get(self.severity)


class SyslogServer(NetBoxModel):
    """A remote syslog server the device ships logs to."""

    syslog_config: models.ForeignKey[SyslogConfig] = models.ForeignKey(
        SyslogConfig, on_delete=models.CASCADE, related_name="servers"
    )
    host: models.GenericIPAddressField[str] = models.GenericIPAddressField(help_text="Remote syslog server IP.")
    port: models.PositiveIntegerField[int] = models.PositiveIntegerField(default=514)
    transport: models.CharField[str] = models.CharField(
        max_length=4, choices=SyslogTransportChoices, default=SyslogTransportChoices.UDP
    )

    class Meta:
        ordering: ClassVar[list[str]] = ["syslog_config", "host", "port"]
        verbose_name = "Syslog Server"

    def __str__(self) -> str:
        return f"{self.syslog_config.device}: {self.host}:{self.port}/{self.transport}"

    def get_absolute_url(self) -> str:
        return reverse("plugins:netbox_system_services:syslogserver", args=[self.pk])


class NTPConfig(NetBoxModel):
    """Per-device NTP roles: whether the device runs an NTP client, listens to broadcasts, and
    whether it also serves time to the LAN."""

    device: models.OneToOneField[Any] = models.OneToOneField(
        "dcim.Device", on_delete=models.CASCADE, related_name="ntp_config"
    )
    enabled: models.BooleanField[bool] = models.BooleanField(default=False, help_text="NTP client/daemon enabled.")
    broadcast: models.BooleanField[bool] = models.BooleanField(
        default=True, help_text="Accept broadcast/multicast time."
    )
    serve_lan: models.BooleanField[bool] = models.BooleanField(
        default=False, help_text="Also act as an NTP server for the LAN."
    )

    class Meta:
        ordering: ClassVar[list[str]] = ["device"]
        verbose_name = "NTP Config"

    def __str__(self) -> str:
        return f"NTP: {self.device}"

    def get_absolute_url(self) -> str:
        return reverse("plugins:netbox_system_services:ntpconfig", args=[self.pk])


class NTPServer(NetBoxModel):
    """An upstream NTP peer/server. ``host`` is a CharField (NTP peers are commonly named, e.g.
    ``pool.ntp.org`` or ``0.pool.ntp.org``, not just IPs)."""

    ntp_config: models.ForeignKey[NTPConfig] = models.ForeignKey(
        NTPConfig, on_delete=models.CASCADE, related_name="servers"
    )
    host: models.CharField[str] = models.CharField(max_length=255, help_text="Upstream NTP server hostname or IP.")
    prefer: models.BooleanField[bool] = models.BooleanField(default=False, help_text="Mark this peer as preferred.")

    class Meta:
        ordering: ClassVar[list[str]] = ["ntp_config", "host"]
        verbose_name = "NTP Server"

    def __str__(self) -> str:
        return f"{self.ntp_config.device}: {self.host}"

    def get_absolute_url(self) -> str:
        return reverse("plugins:netbox_system_services:ntpserver", args=[self.pk])


class DNSResolverConfig(NetBoxModel):
    """The device's OWN stub resolver — how the device resolves names for itself. This is NOT
    authoritative DNS zones (that is netbox-dns's job). ``nameservers`` and ``search_domains`` are
    ordered arrays (resolver query order is significant)."""

    device: models.OneToOneField[Any] = models.OneToOneField(
        "dcim.Device", on_delete=models.CASCADE, related_name="dns_resolver_config"
    )
    mode: models.CharField[str] = models.CharField(
        max_length=8, choices=DNSResolverModeChoices, default=DNSResolverModeChoices.STATIC
    )
    nameservers: ArrayField[list[str]] = ArrayField(
        models.GenericIPAddressField(),
        default=list,
        blank=True,
        help_text="Ordered resolver IPs (query order is significant).",
    )
    search_domains: ArrayField[list[str]] = ArrayField(
        models.CharField(max_length=255),
        default=list,
        blank=True,
        help_text="Ordered DNS search-domain suffixes.",
    )

    class Meta:
        ordering: ClassVar[list[str]] = ["device"]
        verbose_name = "DNS Resolver Config"

    def __str__(self) -> str:
        return f"DNS resolver: {self.device}"

    def get_absolute_url(self) -> str:
        return reverse("plugins:netbox_system_services:dnsresolverconfig", args=[self.pk])

    def get_mode_color(self) -> str | None:
        return DNSResolverModeChoices.colors.get(self.mode)


class DnsForwardZone(NetBoxModel):
    """A per-device conditional DNS forward zone: queries for ``domain`` are forwarded to an
    upstream resolver ``server``. Programmed into the device's local resolver daemon
    (``backend``). Distinct from :class:`DNSResolverConfig` (the device's own stub resolver) —
    this is the device acting as a forwarder for a specific zone."""

    device: models.ForeignKey[Any] = models.ForeignKey(
        "dcim.Device", on_delete=models.CASCADE, related_name="dns_forward_zones"
    )
    domain: models.CharField[str] = models.CharField(max_length=255, help_text="Zone forwarded to the upstream server.")
    server: models.GenericIPAddressField[str] = models.GenericIPAddressField(
        help_text="Upstream resolver IP for this zone."
    )
    port: models.PositiveSmallIntegerField[int] = models.PositiveSmallIntegerField(default=53)
    backend: models.CharField[str] = models.CharField(
        max_length=16, choices=DNSForwardBackendChoices, default=DNSForwardBackendChoices.UNBOUND
    )
    tcp_upstream: models.BooleanField[bool] = models.BooleanField(
        default=False, help_text="Force TCP to the upstream resolver."
    )
    description: models.CharField[str] = models.CharField(max_length=200, blank=True)

    class Meta:
        ordering: ClassVar[list[str]] = ["device", "domain", "server"]
        verbose_name = "DNS Forward Zone"
        constraints: ClassVar[tuple[models.UniqueConstraint, ...]] = (
            models.UniqueConstraint(
                fields=["device", "domain", "server"],
                name="netbox_system_services_dnsforwardzone_unique_device_domain_server",
            ),
        )

    def __str__(self) -> str:
        return f"{self.device}: {self.domain} → {self.server}:{self.port}"

    def get_absolute_url(self) -> str:
        return reverse("plugins:netbox_system_services:dnsforwardzone", args=[self.pk])

    def get_backend_color(self) -> str | None:
        return DNSForwardBackendChoices.colors.get(self.backend)


class SystemTunable(NetBoxModel):
    """A per-device kernel tunable (sysctl). ``name`` is the sysctl key (e.g.
    ``net.inet.ip.forwarding``); ``value`` is the literal value to set."""

    device: models.ForeignKey[Any] = models.ForeignKey(
        "dcim.Device", on_delete=models.CASCADE, related_name="system_tunables"
    )
    name: models.CharField[str] = models.CharField(max_length=255, help_text="sysctl key, e.g. net.inet.ip.forwarding.")
    value: models.CharField[str] = models.CharField(max_length=255, help_text="Literal sysctl value.")
    description: models.CharField[str] = models.CharField(max_length=200, blank=True)

    class Meta:
        ordering: ClassVar[list[str]] = ["device", "name"]
        verbose_name = "System Tunable"
        constraints: ClassVar[tuple[models.UniqueConstraint, ...]] = (
            models.UniqueConstraint(
                fields=["device", "name"],
                name="netbox_system_services_systemtunable_unique_device_name",
            ),
        )

    def __str__(self) -> str:
        return f"{self.device}: {self.name}={self.value}"

    def get_absolute_url(self) -> str:
        return reverse("plugins:netbox_system_services:systemtunable", args=[self.pk])


class DynamicDNSRecord(NetBoxModel):
    """A per-device dynamic-DNS record (ddclient): the device pushes its current public IP to a
    DNS provider for ``fqdn``. ``credential_ref`` is a LOGICAL key into OpenBao, NEVER the token
    value — the secret stays in OpenBao."""

    device: models.ForeignKey[Any] = models.ForeignKey(
        "dcim.Device", on_delete=models.CASCADE, related_name="dynamic_dns_records"
    )
    fqdn: models.CharField[str] = models.CharField(max_length=255, help_text="Fully-qualified name to keep updated.")
    zone: models.CharField[str] = models.CharField(max_length=255, blank=True)
    service: models.CharField[str] = models.CharField(max_length=32, default="cloudflare")
    credential_ref: models.CharField[str] = models.CharField(
        max_length=255, blank=True, help_text="OpenBao secret key — NEVER the token value."
    )
    check_ip_method: models.CharField[str] = models.CharField(max_length=64, blank=True, default="web")
    enabled: models.BooleanField[bool] = models.BooleanField(default=True)

    class Meta:
        ordering: ClassVar[list[str]] = ["device", "fqdn"]
        verbose_name = "Dynamic DNS Record"
        constraints: ClassVar[tuple[models.UniqueConstraint, ...]] = (
            models.UniqueConstraint(
                fields=["device", "fqdn"],
                name="netbox_system_services_dynamicdnsrecord_unique_device_fqdn",
            ),
        )

    def __str__(self) -> str:
        return f"{self.device}: {self.fqdn} ({self.service})"

    def get_absolute_url(self) -> str:
        return reverse("plugins:netbox_system_services:dynamicdnsrecord", args=[self.pk])


class HostMemoryConfig(NetBoxModel):
    """Per-device host memory management: kernel ``vm.swappiness``, a traditional ``/swapfile``,
    and a compressed ``zram`` swap device. Every config field is nullable/blank — an unset field
    means *unmanaged* (the subset semantics the sibling configs use). Maps 1:1 to the memory
    attributes of the ``proxmox_host_config`` tofu resource. ``zram_percent`` and ``zram_size_mb``
    are mutually exclusive (size expressed either relative to RAM or absolute, never both)."""

    device: models.OneToOneField[Any] = models.OneToOneField(
        "dcim.Device", on_delete=models.CASCADE, related_name="host_memory_config"
    )
    swappiness: models.PositiveSmallIntegerField[int | None] = models.PositiveSmallIntegerField(
        null=True,
        blank=True,
        validators=[MaxValueValidator(200)],
        help_text="vm.swappiness (0–200); unset = unmanaged.",
    )
    swap_file_size_mb: models.PositiveIntegerField[int | None] = models.PositiveIntegerField(
        null=True, blank=True, help_text="Traditional /swapfile size in MiB (0 = removed)."
    )
    zram_percent: models.PositiveSmallIntegerField[int | None] = models.PositiveSmallIntegerField(
        null=True,
        blank=True,
        validators=[MaxValueValidator(100)],
        help_text="zram size as a percentage of RAM (mutually exclusive with zram_size_mb).",
    )
    zram_size_mb: models.PositiveIntegerField[int | None] = models.PositiveIntegerField(
        null=True,
        blank=True,
        help_text="Absolute zram size in MiB (mutually exclusive with zram_percent).",
    )
    zram_algorithm: models.CharField[str] = models.CharField(
        max_length=20, blank=True, choices=ZramAlgorithmChoices, help_text="zram compression algorithm."
    )
    zram_priority: models.SmallIntegerField[int | None] = models.SmallIntegerField(
        null=True, blank=True, help_text="zram swap priority (provider default 100 when unset)."
    )

    class Meta:
        ordering: ClassVar[list[str]] = ["device"]
        verbose_name = "Host Memory Config"

    def __str__(self) -> str:
        return f"Host Memory: {self.device}"

    def get_absolute_url(self) -> str:
        return reverse("plugins:netbox_system_services:hostmemoryconfig", args=[self.pk])

    def clean(self) -> None:
        super().clean()
        if self.zram_percent is not None and self.zram_size_mb is not None:
            raise ValidationError("zram_percent and zram_size_mb are mutually exclusive — set at most one.")


class WakeOnLanConfig(NetBoxModel):
    """Per-device Wake-on-LAN posture with two independent roles. (1) *Be woken*: this host's NIC
    is armed to accept magic packets — ``enabled`` + the wake ``interface`` + the ethtool ``mode``;
    the magic-packet MAC target is read LIVE from ``interface`` and is NEVER stored here. (2) *Waker*:
    ``is_waker`` marks this host as one that SENDS magic packets to wake others, whose targets hang
    off it as :class:`WakeOnLanTarget` child rows."""

    device: models.OneToOneField[Any] = models.OneToOneField(
        "dcim.Device", on_delete=models.CASCADE, related_name="wake_on_lan_config"
    )
    device_id: int
    enabled: models.BooleanField[bool] = models.BooleanField(
        default=False, help_text="WoL armed on this host's NIC (be-woken)."
    )
    interface: models.ForeignKey[Any | None] = models.ForeignKey(
        "dcim.Interface",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="+",
        help_text="Wake NIC; its MAC is the magic-packet target (read live, never stored here).",
    )
    mode: models.CharField[str] = models.CharField(
        max_length=10,
        choices=WakeOnLanModeChoices,
        default=WakeOnLanModeChoices.MAGIC,
        help_text="ethtool wol mode.",
    )
    is_waker: models.BooleanField[bool] = models.BooleanField(
        default=False, help_text="This host sends magic packets to wake others."
    )

    class Meta:
        ordering: ClassVar[list[str]] = ["device"]
        verbose_name = "Wake-on-LAN Config"

    def __str__(self) -> str:
        return f"WoL: {self.device}"

    def get_absolute_url(self) -> str:
        return reverse("plugins:netbox_system_services:wakeonlanconfig", args=[self.pk])

    def clean(self) -> None:
        super().clean()
        if self.interface is not None and self.interface.device_id != self.device_id:
            raise ValidationError("The wake interface must belong to this device.")


class WakeOnLanTarget(NetBoxModel):
    """A host that a waker (:class:`WakeOnLanConfig` with ``is_waker=True``) wakes. Child row hanging
    off the waker's config; ``target_device`` is the woken host (its wake MAC is read from that
    device's own :class:`WakeOnLanConfig` interface, never duplicated here)."""

    config: models.ForeignKey[WakeOnLanConfig] = models.ForeignKey(
        WakeOnLanConfig, on_delete=models.CASCADE, related_name="targets"
    )
    target_device: models.ForeignKey[Any] = models.ForeignKey("dcim.Device", on_delete=models.CASCADE, related_name="+")

    class Meta:
        ordering: ClassVar[list[str]] = ["config", "target_device"]
        verbose_name = "Wake-on-LAN Target"
        constraints: ClassVar[tuple[models.UniqueConstraint, ...]] = (
            models.UniqueConstraint(
                fields=["config", "target_device"],
                name="netbox_system_services_wakeonlantarget_unique_config_target",
            ),
        )

    def __str__(self) -> str:
        return f"{self.config.device} -> {self.target_device}"

    def get_absolute_url(self) -> str:
        return reverse("plugins:netbox_system_services:wakeonlantarget", args=[self.pk])


class DnsHostAlias(NetBoxModel):
    """A per-device DNS host override / alias (Unbound host_override or dnsmasq address=)."""

    device: models.ForeignKey[Any] = models.ForeignKey(
        "dcim.Device", on_delete=models.CASCADE, related_name="dns_host_aliases"
    )
    hostname: models.CharField[str] = models.CharField(max_length=255, help_text="FQDN or short hostname to override.")
    target: models.GenericIPAddressField[str] = models.GenericIPAddressField(
        help_text="IP address the hostname resolves to."
    )
    description: models.CharField[str] = models.CharField(max_length=200, blank=True)

    class Meta:
        ordering: ClassVar[list[str]] = ["device", "hostname"]
        verbose_name = "DNS Host Alias"
        verbose_name_plural = "DNS Host Aliases"
        constraints: ClassVar[tuple[models.UniqueConstraint, ...]] = (
            models.UniqueConstraint(
                fields=["device", "hostname"],
                name="netbox_system_services_dnshostalias_unique_device_hostname",
            ),
        )

    def __str__(self) -> str:
        return f"{self.device}: {self.hostname} -> {self.target}"

    def get_absolute_url(self) -> str:
        return reverse("plugins:netbox_system_services:dnshostalias", args=[self.pk])


class DnsmasqHost(NetBoxModel):
    """A per-device dnsmasq static host entry (--host-record)."""

    device: models.ForeignKey[Any] = models.ForeignKey(
        "dcim.Device", on_delete=models.CASCADE, related_name="dnsmasq_hosts"
    )
    hostname: models.CharField[str] = models.CharField(
        max_length=255, help_text="Hostname for the dnsmasq host record."
    )
    ip_address: models.GenericIPAddressField[str] = models.GenericIPAddressField(
        help_text="IP address for the host record."
    )
    description: models.CharField[str] = models.CharField(max_length=200, blank=True)

    class Meta:
        ordering: ClassVar[list[str]] = ["device", "hostname"]
        verbose_name = "Dnsmasq Host"
        constraints: ClassVar[tuple[models.UniqueConstraint, ...]] = (
            models.UniqueConstraint(
                fields=["device", "hostname"],
                name="netbox_system_services_dnsmasqhost_unique_device_hostname",
            ),
        )

    def __str__(self) -> str:
        return f"{self.device}: {self.hostname} -> {self.ip_address}"

    def get_absolute_url(self) -> str:
        return reverse("plugins:netbox_system_services:dnsmasqhost", args=[self.pk])


class DeviceCLILine(NetBoxModel):
    """A per-device raw CLI configuration line (platform-specific escape hatch)."""

    device: models.ForeignKey[Any] = models.ForeignKey(
        "dcim.Device", on_delete=models.CASCADE, related_name="cli_lines"
    )
    line: models.TextField[str] = models.TextField(help_text="Raw CLI line to include in the device config.")
    weight: models.PositiveIntegerField[int] = models.PositiveIntegerField(
        default=100, help_text="Ordering weight (lower = earlier)."
    )
    description: models.CharField[str] = models.CharField(max_length=200, blank=True)

    class Meta:
        ordering: ClassVar[list[str]] = ["device", "weight"]
        verbose_name = "Device CLI Line"

    def __str__(self) -> str:
        return f"{self.device}: {self.line[:60]}"

    def get_absolute_url(self) -> str:
        return reverse("plugins:netbox_system_services:devicecliline", args=[self.pk])


_ACCOUNT_NAME = RegexValidator(
    r"^[a-zA-Z0-9._-]{1,32}$", "1-32 letters, digits, '.', '-' or '_' (the OPNsense user/group name rule)."
)
_SECRET_SEGMENT = re.compile(r"^[a-z0-9][a-z0-9._-]*$")
API_KEY_LEAVES = ("readonly", "write")


class DeviceAccessGroup(NetBoxModel):
    """A local access group on a device (OPNsense System → Access → Groups). Privileges live on
    groups, never on users (Access & Identity: the readonly and iac tiers are groups whose users
    are members). ``privileges`` are the device's own privilege ids, e.g. ``page-all``,
    ``user-config-readonly``."""

    device: models.ForeignKey[Any] = models.ForeignKey(
        "dcim.Device", on_delete=models.CASCADE, related_name="access_groups"
    )
    device_id: int
    name: models.CharField[str] = models.CharField(max_length=32, validators=[_ACCOUNT_NAME])
    privileges: ArrayField[list[str]] = ArrayField(
        models.CharField(max_length=128),
        blank=True,
        default=list,
        help_text="Device privilege ids, e.g. page-all, user-config-readonly.",
    )
    description: models.CharField[str] = models.CharField(max_length=200, blank=True)

    class Meta:
        ordering: ClassVar[list[str]] = ["device", "name"]
        verbose_name = "Device Access Group"
        constraints: ClassVar[tuple[models.UniqueConstraint, ...]] = (
            models.UniqueConstraint(
                fields=["device", "name"],
                name="netbox_system_services_deviceaccessgroup_unique_device_name",
            ),
        )

    def __str__(self) -> str:
        return f"{self.device}: {self.name}"

    def get_absolute_url(self) -> str:
        return reverse("plugins:netbox_system_services:deviceaccessgroup", args=[self.pk])


class DeviceLocalAccount(NetBoxModel):
    """A local account on a device (OPNsense System → Access → Users), a member of one
    :class:`DeviceAccessGroup` and holding no privileges of its own. Its login password is never
    set (the device scrambles one). With ``api_key`` the pipeline mints the account one API key
    and files it at ``secret_ref``, an OpenBao KV path whose leaf is the tier (``readonly`` or
    ``write``). The key itself is NEVER stored here, nor in pipeline state."""

    device: models.ForeignKey[Any] = models.ForeignKey(
        "dcim.Device", on_delete=models.CASCADE, related_name="local_accounts"
    )
    device_id: int | None
    name: models.CharField[str] = models.CharField(max_length=32, validators=[_ACCOUNT_NAME])
    # RESTRICT, not PROTECT: a group with members can't be deleted on its own, but a
    # device delete cascades to both its accounts and its groups in one go.
    group: models.ForeignKey[DeviceAccessGroup] = models.ForeignKey(
        DeviceAccessGroup, on_delete=models.RESTRICT, related_name="members"
    )
    group_id: int | None
    enabled: models.BooleanField[bool] = models.BooleanField(default=True)
    api_key: models.BooleanField[bool] = models.BooleanField(
        default=False, help_text="The pipeline mints this account one API key, filed at secret_ref."
    )
    secret_ref: models.CharField[str] = models.CharField(
        max_length=255,
        blank=True,
        help_text="OpenBao KV path the minted key is filed at, e.g. "
        "prod/boden/infra/hq/hq-opnsense/readonly. NEVER the key itself.",
    )
    description: models.CharField[str] = models.CharField(max_length=200, blank=True)

    class Meta:
        ordering: ClassVar[list[str]] = ["device", "name"]
        verbose_name = "Device Local Account"
        constraints: ClassVar[tuple[models.UniqueConstraint, ...]] = (
            models.UniqueConstraint(
                fields=["device", "name"],
                name="netbox_system_services_devicelocalaccount_unique_device_name",
            ),
        )

    def __str__(self) -> str:
        return f"{self.device}: {self.name}"

    def get_absolute_url(self) -> str:
        return reverse("plugins:netbox_system_services:devicelocalaccount", args=[self.pk])

    def clean(self) -> None:
        super().clean()
        if self.group_id is not None and self.device_id is not None and self.group.device_id != self.device_id:
            raise ValidationError({"group": "The group must belong to this account's device."})
        if self.api_key and not self.secret_ref:
            raise ValidationError({"secret_ref": "An account with an API key needs the OpenBao path it is filed at."})
        if self.secret_ref:
            segments = self.secret_ref.split("/")
            if not all(_SECRET_SEGMENT.match(s) and ".." not in s for s in segments):
                raise ValidationError({"secret_ref": "Plain lower-case path segments, no leading or trailing '/'."})
            if segments[-1] not in API_KEY_LEAVES:
                raise ValidationError({"secret_ref": f"The leaf must be a tier: one of {', '.join(API_KEY_LEAVES)}."})


# --- Resolver (N5, card 593): the device's own Unbound resolver content. Moved here from netbox-pf. ---

# A DNS name as Unbound's DNSBL takes it: lower-case labels of letters, digits, "-" and "_", no trailing dot.
validate_resolver_domain: RegexValidator = RegexValidator(
    r"^(?=.{1,253}$)[a-z0-9_]([a-z0-9_-]{0,61}[a-z0-9_])?(\.[a-z0-9_]([a-z0-9_-]{0,61}[a-z0-9_])?)*$",
    "Enter a lower-case domain name without a trailing dot.",
)


def normalize_domains(domains: Iterable[str] | None) -> list[str]:
    return sorted({d.strip().lower().rstrip(".") for d in domains or () if d.strip()})


def normalize_feeds(feeds: Iterable[str] | None) -> list[str]:
    return sorted({f.strip().lower() for f in feeds or () if f.strip()})


def normalize_servers(servers: Iterable[str] | None) -> list[str]:
    """Strip, lower-case and dedupe server names, keeping their order (the first one listed is preferred)."""
    return list(dict.fromkeys(s.strip().lower() for s in servers or () if s.strip()))


def normalize_domain(domain: str) -> str:
    return domain.strip().rstrip(".").lower()


class ResolverZone(NetBoxModel):
    """A netbox-dns zone served by the device's resolver (Unbound): the pipeline derives the device's host
    overrides from the A/AAAA records of every zone assigned to it."""

    device: models.ForeignKey[Any] = models.ForeignKey(
        "dcim.Device", on_delete=models.CASCADE, related_name="system_resolver_zones"
    )
    zone: models.ForeignKey[Any] = models.ForeignKey(
        "netbox_dns.Zone", on_delete=models.CASCADE, related_name="system_resolver_zones"
    )
    device_id: int
    zone_id: int
    # netbox-pf keeps its own ResolverZone until N5 copies the rows here and pf drops it. Both use
    # Tag.resolverzone_set by default, which NetBox's system check refuses (fields.E304), so this
    # model's tags take a reverse accessor of their own.
    tags: Any = TaggableManager(
        through="extras.TaggedItem",
        ordering=("weight", "name"),
        manager=NetBoxTaggableManager,
        related_name="netbox_system_services_resolverzones",
    )
    description: models.CharField[str] = models.CharField(max_length=200, blank=True)

    class Meta:
        ordering: ClassVar[tuple[str, ...]] = ("device", "zone")
        verbose_name = "Resolver zone"
        constraints: ClassVar[tuple[models.UniqueConstraint, ...]] = (
            models.UniqueConstraint(fields=("device", "zone"), name="%(app_label)s_%(class)s_unique_device_zone"),
        )

    def __str__(self) -> str:
        return f"{self.device}: {self.zone.name}"

    def get_absolute_url(self) -> str:
        return reverse("plugins:netbox_system_services:resolverzone", args=[self.pk])


class ResolverBlocklist(NetBoxModel):
    """A named list of domains the device's resolver (Unbound) refuses. The pipeline merges every list on the
    device into Unbound's DNSBL: exact names into `blocklists`, a `wildcard` list (each name and all of its
    subdomains) into `wildcards`."""

    device: models.ForeignKey[Any] = models.ForeignKey(
        "dcim.Device", on_delete=models.CASCADE, related_name="system_resolver_blocklists"
    )
    name: models.CharField[str] = models.CharField(max_length=100)
    domains: ArrayField[list[str]] = ArrayField(models.CharField(max_length=253, validators=[validate_resolver_domain]))
    wildcard: models.BooleanField[bool] = models.BooleanField(default=False)
    source: models.CharField[str] = models.CharField(
        max_length=200, blank=True, help_text="Where the domains came from."
    )
    description: models.CharField[str] = models.CharField(max_length=200, blank=True)

    class Meta:
        ordering: ClassVar[tuple[str, ...]] = ("device", "name")
        verbose_name = "Resolver blocklist"
        constraints: ClassVar[tuple[models.UniqueConstraint, ...]] = (
            models.UniqueConstraint(fields=("device", "name"), name="%(app_label)s_%(class)s_unique_device_name"),
        )

    def __str__(self) -> str:
        return f"{self.device}: {self.name}"

    def get_absolute_url(self) -> str:
        return reverse("plugins:netbox_system_services:resolverblocklist", args=[self.pk])

    def clean_fields(self, exclude: Collection[str] | None = None) -> None:
        # Normalize before the field validators run, so "B.example.org." is stored as "b.example.org", not rejected.
        self.domains = normalize_domains(self.domains)
        super().clean_fields(exclude)

    def clean(self) -> None:
        super().clean()
        if not self.domains:
            raise ValidationError({"domains": "A blocklist needs at least one domain."})


class ResolverDnsbl(NetBoxModel):
    """The device resolver's DNSBL switch and published feeds (OPNsense Unbound DNSBL). Typed home of the
    retired `unbound_dnsbl_*` device custom fields. No row, or `enabled` false, = no DNSBL managed."""

    device: models.OneToOneField[Any] = models.OneToOneField(
        "dcim.Device", on_delete=models.CASCADE, related_name="resolver_dnsbl"
    )
    enabled: models.BooleanField[bool] = models.BooleanField(default=False)
    feeds: ArrayField[list[str]] = ArrayField(
        models.CharField(max_length=64), default=list, blank=True, help_text="Published feed keys, e.g. oisd1, atf."
    )
    lists: ArrayField[list[str]] = ArrayField(
        models.URLField(max_length=500), default=list, blank=True, help_text="Custom blocklist URLs."
    )
    whitelist: ArrayField[list[str]] = ArrayField(
        models.CharField(max_length=253, validators=[validate_resolver_domain]),
        default=list,
        blank=True,
        help_text="Domains never blocked.",
    )
    nxdomain: models.BooleanField[bool] = models.BooleanField(
        default=False, help_text="Answer blocked names with NXDOMAIN."
    )

    class Meta:
        ordering: ClassVar[tuple[str, ...]] = ("device",)
        verbose_name = "Resolver DNSBL"
        verbose_name_plural = "Resolver DNSBL"

    def __str__(self) -> str:
        return f"{self.device}: DNSBL"

    def get_absolute_url(self) -> str:
        return reverse("plugins:netbox_system_services:resolverdnsbl", args=[self.pk])

    def clean_fields(self, exclude: Collection[str] | None = None) -> None:
        # Normalize before the field validators run (see ResolverBlocklist.clean_fields).
        self.feeds = normalize_feeds(self.feeds)
        self.whitelist = normalize_domains(self.whitelist)
        super().clean_fields(exclude)


class SiteDefaults(NetBoxModel):
    """Site-wide management-plane defaults: upstream DNS, NTP, syslog, SNMP and the login banner (N9).
    Typed home of the retired site custom fields. A device's own config (NTPConfig, SyslogConfig,
    SNMPConfig, DNSResolverConfig, SystemConfig) overrides these; a blank field here means no default.

    SECRET POLICY: `snmp_community_name` is the logical name that keys the community string in OpenBao,
    never the string itself."""

    site: models.OneToOneField[Any] = models.OneToOneField(
        "dcim.Site", on_delete=models.CASCADE, related_name="system_defaults"
    )
    dns_upstream: ArrayField[list[str]] = ArrayField(
        models.GenericIPAddressField(), default=list, blank=True, help_text="Upstream DNS resolver addresses, in order."
    )
    dns_search_domain: models.CharField[str] = models.CharField(
        max_length=253,
        blank=True,
        validators=[validate_resolver_domain],
        help_text="Search domain for unqualified lookups.",
    )
    ntp_servers: ArrayField[list[str]] = ArrayField(
        models.CharField(max_length=255),
        default=list,
        blank=True,
        help_text="NTP servers (names or addresses), in order.",
    )
    syslog_host: models.CharField[str] = models.CharField(
        max_length=255, blank=True, help_text="Remote syslog host (name or address)."
    )
    syslog_port: models.PositiveIntegerField[int | None] = models.PositiveIntegerField(
        null=True, blank=True, validators=[MinValueValidator(1), MaxValueValidator(65535)], help_text="Empty: 514."
    )
    syslog_transport: models.CharField[str] = models.CharField(
        max_length=4, choices=SyslogTransportChoices, blank=True, help_text="Empty: UDP."
    )
    snmp_community_name: models.CharField[str] = models.CharField(
        max_length=64,
        blank=True,
        help_text="Logical name of the read-only community in OpenBao (never the string). Set = SNMP enabled.",
    )
    snmp_contact: models.CharField[str] = models.CharField(max_length=255, blank=True, help_text="SNMP sysContact.")
    snmp_location: models.CharField[str] = models.CharField(
        max_length=255, blank=True, help_text="SNMP sysLocation. Empty: the site's physical address."
    )
    snmp_trap_host: models.CharField[str] = models.CharField(
        max_length=255, blank=True, help_text="SNMP trap receiver (name or address)."
    )
    snmp_trap_port: models.PositiveIntegerField[int | None] = models.PositiveIntegerField(
        null=True, blank=True, validators=[MinValueValidator(1), MaxValueValidator(65535)], help_text="Empty: 162."
    )
    login_banner: models.TextField[str] = models.TextField(blank=True, help_text="SSH and console login banner.")

    class Meta:
        ordering: ClassVar[tuple[str, ...]] = ("site",)
        verbose_name = "Site Defaults"
        verbose_name_plural = "Site Defaults"

    def __str__(self) -> str:
        return f"{self.site}: defaults"

    def get_absolute_url(self) -> str:
        return reverse("plugins:netbox_system_services:sitedefaults", args=[self.pk])

    def clean_fields(self, exclude: Collection[str] | None = None) -> None:
        # Normalize before the field validators run (design rule 11).
        self.dns_search_domain = normalize_domain(self.dns_search_domain)
        self.ntp_servers = normalize_servers(self.ntp_servers)
        super().clean_fields(exclude)

    def clean(self) -> None:
        super().clean()
        if self.syslog_port is not None and not self.syslog_host:
            raise ValidationError({"syslog_port": "A port needs a syslog host."})
        if self.syslog_transport and not self.syslog_host:
            raise ValidationError({"syslog_transport": "A transport needs a syslog host."})
        if self.snmp_trap_port is not None and not self.snmp_trap_host:
            raise ValidationError({"snmp_trap_port": "A port needs a trap host."})
