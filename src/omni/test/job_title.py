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

from omni import API, OmniError, Status
from omni import job_title

from .base import build_mock

if TYPE_CHECKING:
    from omni.job_title import JobTitlePayload


class JobTitleTest(TestCase):

    def setUp(self) -> None:
        TestCase.setUp(self)
        self.api = build_mock()

    def test_list_job_titles(self) -> None:
        result = self.api.list_job_titles(object={"find_s": "Manager", "limit": 5})

        method, url, kwargs = self.api.requests[0]
        self.assertEqual(method, "GET")
        self.assertEqual(url, "http://localhost:8080/omni/job_titles.json")
        self.assertEqual(result, {})
        self.assertEqual(
            kwargs, dict(start_record=0, number_records=5, filter_string="Manager")
        )

    def test_create_job_title(self) -> None:
        payload: JobTitlePayload = {
            "job_title": {"name": "Store Manager", "description": "Manages a store"}
        }
        result = self.api.create_job_title(payload)

        method, url, kwargs = self.api.requests[0]
        self.assertEqual(method, "POST")
        self.assertEqual(url, "http://localhost:8080/omni/job_titles.json")
        self.assertEqual(result, {})
        self.assertEqual(kwargs, dict(data_j=payload))

    def test_get_job_title(self) -> None:
        result = self.api.get_job_title(1)

        method, url, kwargs = self.api.requests[0]
        self.assertEqual(method, "GET")
        self.assertEqual(url, "http://localhost:8080/omni/job_titles/1.json")
        self.assertEqual(result, {})
        self.assertEqual(kwargs, {})

    def test_update_job_title(self) -> None:
        payload: JobTitlePayload = {"job_title": {"name": "Shop Manager"}}
        result = self.api.update_job_title(1, payload)

        method, url, kwargs = self.api.requests[0]
        self.assertEqual(method, "PUT")
        self.assertEqual(url, "http://localhost:8080/omni/job_titles/1.json")
        self.assertEqual(result, {})
        self.assertEqual(kwargs, dict(data_j=payload))

    def test_markers(self) -> None:
        # every type the stub declares has a marker in the module and
        # nothing else does, so that a name the checker accepts from the
        # module may be imported at runtime as well
        path = splitext(job_title.__file__)[0] + ".pyi"
        with open(path) as file:
            names = findall(r"^class (\w+)\(\w+\):", file.read(), M)
        names = [name for name in names if not name.endswith("API")]
        markers = [
            name
            for name, value in vars(job_title).items()
            if isinstance(value, type) and issubclass(value, dict)
        ]

        self.assertEqual(len(names), 3)
        self.assertEqual(markers, names)
        for name in names:
            self.assertEqual(getattr(job_title, name)(), {})


class JobTitleLiveTest(TestCase):

    def setUp(self) -> None:
        TestCase.setUp(self)
        if not environ.get("OMNI_TEST_LIVE"):
            self.skipTest("no live omni instance configured")
        self.api = API()

    def test_crud(self) -> None:
        name = "omni_api_test_job_title_%s" % uuid4().hex[:8]
        payload: JobTitlePayload = {
            "job_title": {"name": name, "description": "Manages a store"}
        }
        created = self.api.create_job_title(payload)
        self.assertNotEqual(created["object_id"], None)
        self.assertEqual(created["_class"], "JobTitle")
        self.assertEqual(created["name"], name)
        self.assertEqual(created["description"], "Manages a store")
        self.assertEqual(created["representation"], name)
        self.assertEqual(created["status"], Status.ENABLED)

        full = self.api.get_job_title(created["object_id"])
        self.assertEqual(full["object_id"], created["object_id"])
        self.assertEqual(full["name"], name)
        self.assertEqual("employees" in full, False)

        job_titles = self.api.list_job_titles(object={"find_s": name})
        self.assertEqual(
            [value["object_id"] for value in job_titles], [full["object_id"]]
        )

        update: JobTitlePayload = {"job_title": {"description": "Manages the stores"}}
        updated = self.api.update_job_title(created["object_id"], update)
        self.assertEqual(updated["name"], name)
        self.assertEqual(updated["description"], "Manages the stores")

        invalid: JobTitlePayload = {"job_title": {"description": "No name"}}
        for value in (payload, invalid):
            with self.assertRaises(OmniError) as context:
                self.api.create_job_title(value)
            self.assertEqual(context.exception.name(), "ModelValidationError")
        job_titles = self.api.list_job_titles(object={"find_s": name})
        self.assertEqual(
            [value["object_id"] for value in job_titles], [full["object_id"]]
        )
