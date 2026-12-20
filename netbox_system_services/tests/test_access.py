# SPDX-License-Identifier: AGPL-3.0-or-later
"""Device access groups and local accounts, against a real DB (no mocks): constraints, the
group-on-the-same-device rule, and the secret_ref rules (a path to a tier leaf, never a key)."""

from __future__ import annotations

from typing import Any, ClassVar

from django.core.exceptions import ValidationError
from django.db import transaction
from django.db.models import Model
from django.db.models.deletion import RestrictedError
from django.db.utils import IntegrityError
from django.test import TestCase
from netbox_services.orm import manager
from utilities.testing import APIViewTestCases, create_test_device

from netbox_system_services.models import DeviceAccessGroup, DeviceLocalAccount

REF = "prod/boden/infra/hq/hq-opnsense/readonly"


class DeviceAccessGroupModelTest(TestCase):
    device: Any

    @classmethod
    def setUpTestData(cls) -> None:
        cls.device = create_test_device("fw1")

    def test_create_str_url_and_privileges(self) -> None:
        g = manager(DeviceAccessGroup).create(
            device=self.device, name="readonly", privileges=["page-all", "user-config-readonly"]
        )
        g.full_clean()
        g.refresh_from_db()
        self.assertEqual(str(g), f"{self.device}: readonly")
        self.assertIn("/plugins/system-services/device-access-groups/", g.get_absolute_url())
        self.assertEqual(g.privileges, ["page-all", "user-config-readonly"])

    def test_privileges_default_empty(self) -> None:
        self.assertEqual(manager(DeviceAccessGroup).create(device=self.device, name="g").privileges, [])

    def test_unique_per_device(self) -> None:
        manager(DeviceAccessGroup).create(device=self.device, name="readonly")
        with self.assertRaises(IntegrityError), transaction.atomic():
            manager(DeviceAccessGroup).create(device=self.device, name="readonly")

    def test_same_name_on_another_device(self) -> None:
        manager(DeviceAccessGroup).create(device=self.device, name="readonly")
        manager(DeviceAccessGroup).create(device=create_test_device("fw2"), name="readonly").full_clean()

    def test_name_rule(self) -> None:
        for bad in ("has space", "x" * 33, "semi;colon"):
            with self.subTest(bad=bad), self.assertRaises(ValidationError):
                DeviceAccessGroup(device=self.device, name=bad).full_clean()


class DeviceLocalAccountModelTest(TestCase):
    foreign_group: Any
    group: Any
    other: Any
    device: Any

    @classmethod
    def setUpTestData(cls) -> None:
        cls.device = create_test_device("fw1")
        cls.other = create_test_device("fw2")
        cls.group = manager(DeviceAccessGroup).create(device=cls.device, name="readonly")
        cls.foreign_group = manager(DeviceAccessGroup).create(device=cls.other, name="readonly")

    def account(self, **kw: Any) -> DeviceLocalAccount:
        return DeviceLocalAccount(**{"device": self.device, "name": "readonly", "group": self.group, **kw})

    def test_create_defaults_str_url(self) -> None:
        a = self.account()
        a.full_clean()
        a.save()
        self.assertTrue(a.enabled)
        self.assertFalse(a.api_key)
        self.assertEqual(a.secret_ref, "")
        self.assertEqual(str(a), f"{self.device}: readonly")
        self.assertIn("/plugins/system-services/device-local-accounts/", a.get_absolute_url())

    def test_api_key_with_tier_leaf(self) -> None:
        for leaf in ("readonly", "write"):
            with self.subTest(leaf=leaf):
                self.account(api_key=True, secret_ref=f"prod/boden/infra/hq/hq-opnsense/{leaf}").full_clean()

    def test_api_key_needs_secret_ref(self) -> None:
        with self.assertRaises(ValidationError) as cm:
            self.account(api_key=True).full_clean()
        self.assertIn("secret_ref", cm.exception.message_dict)

    def test_secret_ref_leaf_must_be_a_tier(self) -> None:
        with self.assertRaises(ValidationError) as cm:
            self.account(api_key=True, secret_ref="prod/boden/infra/hq/hq-opnsense/root").full_clean()
        self.assertIn("secret_ref", cm.exception.message_dict)

    def test_secret_ref_shape(self) -> None:
        for bad in (
            "/prod/x/readonly",
            "prod/x/readonly/",
            "prod//readonly",
            "Prod/x/readonly",
            "prod/../readonly",
            "prod/x y/readonly",
        ):
            with self.subTest(bad=bad), self.assertRaises(ValidationError):
                self.account(api_key=True, secret_ref=bad).full_clean()

    def test_group_must_be_on_the_same_device(self) -> None:
        with self.assertRaises(ValidationError) as cm:
            self.account(group=self.foreign_group).full_clean()
        self.assertIn("group", cm.exception.message_dict)

    def test_unique_per_device(self) -> None:
        self.account().save()
        with self.assertRaises(IntegrityError), transaction.atomic():
            self.account().save()

    def test_group_with_members_is_protected(self) -> None:
        self.account().save()
        with self.assertRaises(RestrictedError):
            self.group.delete()

    def test_device_delete_cascades(self) -> None:
        self.account().save()
        self.device.delete()
        self.assertFalse(manager(DeviceLocalAccount).exists())
        self.assertFalse(manager(DeviceAccessGroup).filter(name="readonly", device__name="fw1").exists())


class _PluginAPI:
    view_namespace: str = "plugins-api:netbox_system_services"


class DeviceAccessGroupAPITest(
    _PluginAPI,
    APIViewTestCases.GetObjectViewTestCase,
    APIViewTestCases.ListObjectsViewTestCase,
    APIViewTestCases.CreateObjectViewTestCase,
    APIViewTestCases.UpdateObjectViewTestCase,
    APIViewTestCases.DeleteObjectViewTestCase,
):
    create_data: ClassVar[Any]
    model: type[Model] = DeviceAccessGroup
    brief_fields: ClassVar[Any] = ["device", "display", "id", "name", "url"]
    bulk_update_data: ClassVar[Any] = {"description": "bulk"}

    @classmethod
    def setUpTestData(cls) -> None:
        d = create_test_device("fw-api")
        manager(DeviceAccessGroup).bulk_create([DeviceAccessGroup(device=d, name=f"g{i}") for i in range(3)])
        cls.create_data = [
            {"device": d.pk, "name": "readonly", "privileges": ["page-all", "user-config-readonly"]},
            {"device": d.pk, "name": "iac", "privileges": ["page-all"]},
            {"device": d.pk, "name": "empty"},
        ]


class DeviceLocalAccountAPITest(
    _PluginAPI,
    APIViewTestCases.GetObjectViewTestCase,
    APIViewTestCases.ListObjectsViewTestCase,
    APIViewTestCases.CreateObjectViewTestCase,
    APIViewTestCases.UpdateObjectViewTestCase,
    APIViewTestCases.DeleteObjectViewTestCase,
):
    create_data: ClassVar[Any]
    model: type[Model] = DeviceLocalAccount
    brief_fields: ClassVar[Any] = ["device", "display", "id", "name", "url"]
    bulk_update_data: ClassVar[Any] = {"description": "bulk"}

    @classmethod
    def setUpTestData(cls) -> None:
        d = create_test_device("fw-api")
        g = manager(DeviceAccessGroup).create(device=d, name="readonly")
        manager(DeviceLocalAccount).bulk_create([DeviceLocalAccount(device=d, name=f"u{i}", group=g) for i in range(3)])
        cls.create_data = [
            {"device": d.pk, "name": "readonly", "group": g.pk, "api_key": True, "secret_ref": REF},
            {"device": d.pk, "name": "audit", "group": g.pk, "enabled": False},
            {"device": d.pk, "name": "plain", "group": g.pk},
        ]

    def test_api_rejects_key_without_secret_ref(self) -> None:
        self.add_permissions("netbox_system_services.add_devicelocalaccount")
        g = manager(DeviceAccessGroup).get(name="readonly")
        r = self.client.post(
            self._get_list_url(),
            {"device": g.device_id, "name": "nokey", "group": g.pk, "api_key": True},
            format="json",
            **self.header,
        )
        self.assertEqual(r.status_code, 400)
        self.assertIn("secret_ref", r.data)
