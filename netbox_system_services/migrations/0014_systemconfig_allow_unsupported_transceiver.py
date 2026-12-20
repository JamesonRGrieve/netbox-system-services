# SPDX-License-Identifier: AGPL-3.0-or-later
from __future__ import annotations

from typing import TYPE_CHECKING

from django.db import migrations, models

if TYPE_CHECKING:
    from django.db.migrations.operations.base import Operation


class Migration(migrations.Migration):

    dependencies: list[tuple[str, str]] = [
        ("netbox_system_services", "0013_deviceaccessgroup_devicelocalaccount"),
    ]

    operations: list[Operation] = [
        migrations.AddField(
            model_name="systemconfig",
            name="allow_unsupported_transceiver",
            field=models.BooleanField(
                default=False,
                help_text="Let the switch bring up third-party optics/DACs it does not recognise "
                          "(AOS-S `allow-unsupported-transceiver`). False = the switch default.",
            ),
        ),
    ]
