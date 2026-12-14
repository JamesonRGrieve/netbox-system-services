# SPDX-License-Identifier: AGPL-3.0-or-later
"""ResolverZone.tags gets its own reverse accessor, so it can load beside netbox-pf's ResolverZone.

State only: a TaggableManager's related_name changes no table or column.
"""

import taggit.managers
from django.db import migrations


class Migration(migrations.Migration):
    dependencies = [
        ("extras", "0138_customfieldchoiceset_choice_colors"),
        ("netbox_system_services", "0015_resolverzone_resolverblocklist_resolverdnsbl"),
    ]

    operations = [
        migrations.SeparateDatabaseAndState(
            state_operations=[
                migrations.AlterField(
                    model_name="resolverzone",
                    name="tags",
                    field=taggit.managers.TaggableManager(
                        related_name="netbox_system_services_resolverzones",
                        through="extras.TaggedItem",
                        to="extras.Tag",
                    ),
                ),
            ],
            database_operations=[],
        ),
    ]
