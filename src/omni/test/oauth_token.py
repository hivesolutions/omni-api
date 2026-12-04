#!/usr/bin/python
# -*- coding: utf-8 -*-

# Hive Omni ERP
# Copyright (c) 2008-2024 Hive Solutions Lda.
#
# This file is part of Hive Omni ERP.
#
# Hive Omni ERP is free software: you can redistribute it and/or modify
# it under the terms of the Apache License as published by the Apache
# Foundation, either version 2.0 of the License, or (at your option) any
# later version.
#
# Hive Omni ERP is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# Apache License for more details.
#
# You should have received a copy of the Apache License along with
# Hive Omni ERP. If not, see <http://www.apache.org/licenses/>.

__author__ = "João Magalhães <joamag@hive.pt>"
""" The author(s) of the module """

__copyright__ = "Copyright (c) 2008-2024 Hive Solutions Lda."
""" The copyright for the module """

__license__ = "Apache License, Version 2.0"
""" The license for the module """


from os import environ
from os.path import splitext
from re import M, findall
from unittest import TestCase
from uuid import uuid4
from typing import TYPE_CHECKING

from omni import (
    API,
    AclValue,
    OauthTokenAuthorized,
    OauthTokenExpiration,
    OmniError,
    Status,
)
from omni import oauth_token

from .base import build_mock

if TYPE_CHECKING:
    from omni.oauth_token import OauthTokenPayload


class OauthTokenTest(TestCase):

    def setUp(self) -> None:
        TestCase.setUp(self)
        self.api = build_mock()

    def test_list_oauth_tokens(self) -> None:
        result = self.api.list_oauth_tokens(object={"find_s": "Stock", "limit": 5})

        method, url, kwargs = self.api.requests[0]
        self.assertEqual(method, "GET")
        self.assertEqual(url, "http://localhost:8080/omni/oauth_tokens.json")
        self.assertEqual(result, {})
        self.assertEqual(
            kwargs, dict(start_record=0, number_records=5, filter_string="Stock")
        )

    def test_create_oauth_token(self) -> None:
        payload: OauthTokenPayload = {
            "oauth_access_token": {"name": "Stock Sync", "note": "Nightly import"},
            "expiration": OauthTokenExpiration.MONTH,
            "acl_entries": [
                {"name": "inventory.product.list", "value": AclValue.ALLOW},
                {"name": "inventory.product.show", "value": AclValue.ALLOW},
            ],
        }
        result = self.api.create_oauth_token(payload)

        method, url, kwargs = self.api.requests[0]
        self.assertEqual(method, "POST")
        self.assertEqual(url, "http://localhost:8080/omni/oauth_tokens.json")
        self.assertEqual(result, {})
        self.assertEqual(kwargs, dict(data_j=payload))

    def test_get_oauth_token(self) -> None:
        result = self.api.get_oauth_token(1)

        method, url, kwargs = self.api.requests[0]
        self.assertEqual(method, "GET")
        self.assertEqual(url, "http://localhost:8080/omni/oauth_tokens/1.json")
        self.assertEqual(result, {})
        self.assertEqual(kwargs, dict())

    def test_delete_oauth_token(self) -> None:
        self.api.delete_oauth_token(1)

        method, url, kwargs = self.api.requests[0]
        self.assertEqual(method, "POST")
        self.assertEqual(url, "http://localhost:8080/omni/oauth_tokens/1/delete.json")
        self.assertEqual("data_j" in kwargs, False)

    def test_regenerate_oauth_token(self) -> None:
        result = self.api.regenerate_oauth_token(1)

        method, url, kwargs = self.api.requests[0]
        self.assertEqual(method, "POST")
        self.assertEqual(
            url, "http://localhost:8080/omni/oauth_tokens/1/regenerate.json"
        )
        self.assertEqual(result, {})
        self.assertEqual("data_j" in kwargs, False)

    def test_expiration(self) -> None:
        self.assertEqual(
            [
                OauthTokenExpiration.MONTH,
                OauthTokenExpiration.QUARTER,
                OauthTokenExpiration.YEAR,
                OauthTokenExpiration.DATE,
                OauthTokenExpiration.NEVER,
            ],
            ["month", "quarter", "year", "date", "never"],
        )

    def test_authorized(self) -> None:
        self.assertEqual(
            [OauthTokenAuthorized.UNAUTHORIZED, OauthTokenAuthorized.AUTHORIZED],
            [1, 2],
        )

    def test_markers(self) -> None:
        # every type the stub declares has a marker in the module and
        # nothing else does, so that a name the checker accepts from the
        # module may be imported at runtime as well
        path = splitext(oauth_token.__file__)[0] + ".pyi"
        with open(path) as file:
            names = findall(r"^class (\w+)\(\w+\):", file.read(), M)
        names = [name for name in names if not name.endswith("API")]
        markers = [
            name
            for name, value in vars(oauth_token).items()
            if isinstance(value, type) and issubclass(value, dict)
        ]

        self.assertEqual(len(names), 5)
        self.assertEqual(markers, names)
        for name in names:
            self.assertEqual(getattr(oauth_token, name)(), {})


class OauthTokenLiveTest(TestCase):

    def setUp(self) -> None:
        TestCase.setUp(self)
        if not environ.get("OMNI_TEST_LIVE"):
            self.skipTest("no live omni instance configured")
        self.api = API()

    def test_crud(self) -> None:
        suffix = uuid4().hex[:6].upper()
        name = "omni_api_test_oauth_token_%s" % suffix
        payload: OauthTokenPayload = {
            "oauth_access_token": {"name": name},
            "expiration": OauthTokenExpiration.MONTH,
            "acl_entries": [{"name": "foundation.store.list", "value": AclValue.ALLOW}],
        }
        created = self.api.create_oauth_token(payload)
        # deletes the token whatever the result of the checks, as a token
        # left on the live instance would still start sessions
        try:
            self.assertNotEqual(created["object_id"], None)
            self.assertEqual(created["_class"], "OauthAccessToken")
            self.assertEqual(created["name"], name)
            self.assertEqual(created["scope"], "foundation.store.list")
            self.assertNotEqual(created["expiration_date"], None)
            self.assertEqual(created["status"], Status.ENABLED)
            self.assertEqual(created["authorized"], OauthTokenAuthorized.AUTHORIZED)
            self.assertNotEqual(created["access_token"], None)

            full = self.api.get_oauth_token(created["object_id"])
            self.assertEqual(full["object_id"], created["object_id"])
            self.assertEqual(full["name"], name)
            self.assertEqual("access_token" in full, False)
            self.assertNotEqual(full["_user"]["username"], None)
            self.assertEqual(full["redirect_uri"], None)
            self.assertNotEqual(full["authorization_code_date"], None)
            self.assertEqual(
                [entry["name"] for entry in full.get("acl_entries", [])],
                ["foundation.store.list"],
            )

            oauth_tokens = self.api.list_oauth_tokens(object={"find_s": name})
            self.assertEqual(
                [value["object_id"] for value in oauth_tokens], [full["object_id"]]
            )
            self.assertEqual(
                oauth_tokens[0]["_user"]["username"], full["_user"]["username"]
            )

            regenerated = self.api.regenerate_oauth_token(created["object_id"])
            self.assertEqual(regenerated["object_id"], created["object_id"])
            self.assertNotEqual(regenerated["access_token"], created["access_token"])

            invalid: OauthTokenPayload = {
                "oauth_access_token": {"name": name},
                "acl_entries": [],
            }
            with self.assertRaises(OmniError) as context:
                refused = self.api.create_oauth_token(invalid)
                self.api.delete_oauth_token(refused["object_id"])
            self.assertEqual(context.exception.name(), "ModelValidationError")
        finally:
            self.api.delete_oauth_token(created["object_id"])
        oauth_tokens = self.api.list_oauth_tokens(object={"find_s": name})
        self.assertEqual(oauth_tokens, [])
