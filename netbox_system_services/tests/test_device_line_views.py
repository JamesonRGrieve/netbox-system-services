# SPDX-License-Identifier: AGPL-3.0-or-later
"""DNS host alias, dnsmasq host and device CLI line pages (list, detail, add, edit, delete) against a real DB."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any, ClassVar

from utilities.testing import ViewTestCases, create_test_device

from netbox_system_services.models import DeviceCLILine, DnsHostAlias, DnsmasqHost

if TYPE_CHECKING:
    from django.db.models import Model


class DnsHostAliasViewTest(
    ViewTestCases.GetObjectViewTestCase,
    ViewTestCases.GetObjectChangelogViewTestCase,
    ViewTestCases.CreateObjectViewTestCase,
    ViewTestCases.EditObjectViewTestCase,
    ViewTestCases.DeleteObjectViewTestCase,
    ViewTestCases.ListObjectsViewTestCase,
    ViewTestCases.BulkDeleteObjectsViewTestCase,
):
    form_data: ClassVar[dict[str, Any]]
    model: type[Model] = DnsHostAlias

    def _get_base_url(self) -> str:
        return "plugins:netbox_system_services:dnshostalias_{}"

    @classmethod
    def setUpTestData(cls) -> None:
        device = create_test_device("dnshostalias-dev")
        DnsHostAlias.objects.bulk_create(
            [DnsHostAlias(device=device, hostname=f"host-{i}.example.com", target=f"192.0.2.{i + 1}") for i in range(3)]
        )
        cls.form_data = {
            "device": device.pk,
            "hostname": "new.example.com",
            "target": "192.0.2.50",
            "description": "new",
        }


class DnsmasqHostViewTest(
    ViewTestCases.GetObjectViewTestCase,
    ViewTestCases.GetObjectChangelogViewTestCase,
    ViewTestCases.CreateObjectViewTestCase,
    ViewTestCases.EditObjectViewTestCase,
    ViewTestCases.DeleteObjectViewTestCase,
    ViewTestCases.ListObjectsViewTestCase,
    ViewTestCases.BulkDeleteObjectsViewTestCase,
):
    form_data: ClassVar[dict[str, Any]]
    model: type[Model] = DnsmasqHost

    def _get_base_url(self) -> str:
        return "plugins:netbox_system_services:dnsmasqhost_{}"

    @classmethod
    def setUpTestData(cls) -> None:
        device = create_test_device("dnsmasqhost-dev")
        DnsmasqHost.objects.bulk_create(
            [DnsmasqHost(device=device, hostname=f"host-{i}", ip_address=f"192.0.2.{i + 1}") for i in range(3)]
        )
        cls.form_data = {"device": device.pk, "hostname": "new-host", "ip_address": "192.0.2.50", "description": "new"}


class DeviceCLILineViewTest(
    ViewTestCases.GetObjectViewTestCase,
    ViewTestCases.GetObjectChangelogViewTestCase,
    ViewTestCases.CreateObjectViewTestCase,
    ViewTestCases.EditObjectViewTestCase,
    ViewTestCases.DeleteObjectViewTestCase,
    ViewTestCases.ListObjectsViewTestCase,
    ViewTestCases.BulkDeleteObjectsViewTestCase,
):
    form_data: ClassVar[dict[str, Any]]
    model: type[Model] = DeviceCLILine

    def _get_base_url(self) -> str:
        return "plugins:netbox_system_services:devicecliline_{}"

    @classmethod
    def setUpTestData(cls) -> None:
        device = create_test_device("devicecliline-dev")
        DeviceCLILine.objects.bulk_create(
            [DeviceCLILine(device=device, line=f"feature {i}", weight=100 + i) for i in range(3)]
        )
        cls.form_data = {"device": device.pk, "line": "feature new", "weight": 50, "description": "new"}
