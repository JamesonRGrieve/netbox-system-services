# SPDX-License-Identifier: AGPL-3.0-or-later
"""N9 (card 593): SiteDefaults, the typed home of the site-level DNS, NTP, syslog, SNMP and banner custom
fields. Schema only: the values are copied by an API script, then the custom fields are retired."""

from __future__ import annotations

from typing import TYPE_CHECKING

import django.contrib.postgres.fields
import django.core.validators
import django.db.models.deletion
import netbox.models.deletion
import taggit.managers
import utilities.json
from django.db import migrations, models

if TYPE_CHECKING:
    from django.db.migrations.operations.base import Operation

DOMAIN = django.core.validators.RegexValidator(
    "^(?=.{1,253}$)[a-z0-9_]([a-z0-9_-]{0,61}[a-z0-9_])?(\\.[a-z0-9_]([a-z0-9_-]{0,61}[a-z0-9_])?)*$",
    "Enter a lower-case domain name without a trailing dot.",
)
PORT = [django.core.validators.MinValueValidator(1), django.core.validators.MaxValueValidator(65535)]


class Migration(migrations.Migration):
    dependencies: list[tuple[str, str]] = [
        ("dcim", "0234_cablepath_nodes_index"),
        ("extras", "0138_customfieldchoiceset_choice_colors"),
        ("netbox_system_services", "0016_resolverzone_tags_related_name"),
    ]

    operations: list[Operation] = [
        migrations.CreateModel(
            name="SiteDefaults",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False)),
                ("created", models.DateTimeField(auto_now_add=True, null=True)),
                ("last_updated", models.DateTimeField(auto_now=True, null=True)),
                (
                    "custom_field_data",
                    models.JSONField(blank=True, default=dict, encoder=utilities.json.CustomFieldJSONEncoder),
                ),
                (
                    "dns_upstream",
                    django.contrib.postgres.fields.ArrayField(
                        base_field=models.GenericIPAddressField(),
                        blank=True,
                        default=list,
                        help_text="Upstream DNS resolver addresses, in order.",
                        size=None,
                    ),
                ),
                (
                    "dns_search_domain",
                    models.CharField(
                        blank=True,
                        help_text="Search domain for unqualified lookups.",
                        max_length=253,
                        validators=[DOMAIN],
                    ),
                ),
                (
                    "ntp_servers",
                    django.contrib.postgres.fields.ArrayField(
                        base_field=models.CharField(max_length=255),
                        blank=True,
                        default=list,
                        help_text="NTP servers (names or addresses), in order.",
                        size=None,
                    ),
                ),
                (
                    "syslog_host",
                    models.CharField(blank=True, help_text="Remote syslog host (name or address).", max_length=255),
                ),
                (
                    "syslog_port",
                    models.PositiveIntegerField(blank=True, help_text="Empty: 514.", null=True, validators=PORT),
                ),
                (
                    "syslog_transport",
                    models.CharField(blank=True, help_text="Empty: UDP.", max_length=4),
                ),
                (
                    "snmp_community_name",
                    models.CharField(
                        blank=True,
                        help_text="Logical name of the read-only community in OpenBao (never the string). Set = SNMP enabled.",
                        max_length=64,
                    ),
                ),
                ("snmp_contact", models.CharField(blank=True, help_text="SNMP sysContact.", max_length=255)),
                (
                    "snmp_location",
                    models.CharField(
                        blank=True, help_text="SNMP sysLocation. Empty: the site's physical address.", max_length=255
                    ),
                ),
                (
                    "snmp_trap_host",
                    models.CharField(blank=True, help_text="SNMP trap receiver (name or address).", max_length=255),
                ),
                (
                    "snmp_trap_port",
                    models.PositiveIntegerField(blank=True, help_text="Empty: 162.", null=True, validators=PORT),
                ),
                ("login_banner", models.TextField(blank=True, help_text="SSH and console login banner.")),
                (
                    "site",
                    models.OneToOneField(
                        on_delete=django.db.models.deletion.CASCADE, related_name="system_defaults", to="dcim.site"
                    ),
                ),
                ("tags", taggit.managers.TaggableManager(through="extras.TaggedItem", to="extras.Tag")),
            ],
            options={"verbose_name": "Site Defaults", "verbose_name_plural": "Site Defaults", "ordering": ("site",)},
            bases=(netbox.models.deletion.DeleteMixin, models.Model),
        ),
    ]
