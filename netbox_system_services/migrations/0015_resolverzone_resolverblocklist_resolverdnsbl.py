# SPDX-License-Identifier: AGPL-3.0-or-later
"""N5 (card 593): the device resolver's zones, blocklists and DNSBL move here from netbox-pf. Schema only:
existing pf ResolverZone rows are copied by an API script, so this migration doesn't depend on netbox_pf."""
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


def _base():
    return [
        ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False)),
        ("created", models.DateTimeField(auto_now_add=True, null=True)),
        ("last_updated", models.DateTimeField(auto_now=True, null=True)),
        ("custom_field_data", models.JSONField(blank=True, default=dict, encoder=utilities.json.CustomFieldJSONEncoder)),
    ]


class Migration(migrations.Migration):

    dependencies: list[tuple[str, str]] = [
        ("dcim", "0234_cablepath_nodes_index"),
        ("extras", "0138_customfieldchoiceset_choice_colors"),
        ("netbox_dns", "0031_record_netbox_dns_record_name_and_more"),
        ("netbox_system_services", "0014_systemconfig_allow_unsupported_transceiver"),
    ]

    operations: list[Operation] = [
        migrations.CreateModel(
            name="ResolverZone",
            fields=_base() + [
                ("description", models.CharField(blank=True, max_length=200)),
                ("device", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="system_resolver_zones", to="dcim.device")),
                ("zone", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="system_resolver_zones", to="netbox_dns.zone")),
                ("tags", taggit.managers.TaggableManager(through="extras.TaggedItem", to="extras.Tag")),
            ],
            options={
                "verbose_name": "Resolver zone",
                "ordering": ("device", "zone"),
                "constraints": [models.UniqueConstraint(fields=("device", "zone"), name="netbox_system_services_resolverzone_unique_device_zone")],
            },
            bases=(netbox.models.deletion.DeleteMixin, models.Model),
        ),
        migrations.CreateModel(
            name="ResolverBlocklist",
            fields=_base() + [
                ("name", models.CharField(max_length=100)),
                ("domains", django.contrib.postgres.fields.ArrayField(base_field=models.CharField(max_length=253, validators=[DOMAIN]), size=None)),
                ("wildcard", models.BooleanField(default=False)),
                ("source", models.CharField(blank=True, help_text="Where the domains came from.", max_length=200)),
                ("description", models.CharField(blank=True, max_length=200)),
                ("device", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="system_resolver_blocklists", to="dcim.device")),
                ("tags", taggit.managers.TaggableManager(through="extras.TaggedItem", to="extras.Tag")),
            ],
            options={
                "verbose_name": "Resolver blocklist",
                "ordering": ("device", "name"),
                "constraints": [models.UniqueConstraint(fields=("device", "name"), name="netbox_system_services_resolverblocklist_unique_device_name")],
            },
            bases=(netbox.models.deletion.DeleteMixin, models.Model),
        ),
        migrations.CreateModel(
            name="ResolverDnsbl",
            fields=_base() + [
                ("enabled", models.BooleanField(default=False)),
                ("feeds", django.contrib.postgres.fields.ArrayField(base_field=models.CharField(max_length=64), blank=True, default=list, help_text="Published feed keys, e.g. oisd1, atf.", size=None)),
                ("lists", django.contrib.postgres.fields.ArrayField(base_field=models.URLField(max_length=500), blank=True, default=list, help_text="Custom blocklist URLs.", size=None)),
                ("whitelist", django.contrib.postgres.fields.ArrayField(base_field=models.CharField(max_length=253, validators=[DOMAIN]), blank=True, default=list, help_text="Domains never blocked.", size=None)),
                ("nxdomain", models.BooleanField(default=False, help_text="Answer blocked names with NXDOMAIN.")),
                ("device", models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, related_name="resolver_dnsbl", to="dcim.device")),
                ("tags", taggit.managers.TaggableManager(through="extras.TaggedItem", to="extras.Tag")),
            ],
            options={"verbose_name": "Resolver DNSBL", "verbose_name_plural": "Resolver DNSBL", "ordering": ("device",)},
            bases=(netbox.models.deletion.DeleteMixin, models.Model),
        ),
    ]
