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

from omni import API, ConfigurationSettingType, ConfigurationSource
from omni import configuration

from .base import build_mock


class ConfigurationTest(TestCase):

    def setUp(self) -> None:
        TestCase.setUp(self)
        self.api = build_mock()

    def test_get_configuration(self) -> None:
        result = self.api.get_configuration()

        method, url, kwargs = self.api.requests[0]
        self.assertEqual(method, "GET")
        self.assertEqual(url, "http://localhost:8080/omni/configuration.json")
        self.assertEqual(kwargs, {})
        self.assertEqual(result, {})

    def test_markers(self) -> None:
        # every type the stub declares has a marker in the module and
        # nothing else does, so that a name the checker accepts from the
        # module may be imported at runtime as well
        path = splitext(configuration.__file__)[0] + ".pyi"
        with open(path) as file:
            names = findall(r"^class (\w+)\(\w+\):", file.read(), M)
        names = [name for name in names if not name.endswith("API")]
        markers = [
            name
            for name, value in vars(configuration).items()
            if isinstance(value, type) and issubclass(value, dict)
        ]

        self.assertEqual(len(names), 3)
        self.assertEqual(markers, names)
        for name in names:
            self.assertEqual(getattr(configuration, name)(), {})

    def test_source(self) -> None:
        self.assertEqual(
            [
                ConfigurationSource.SETTING,
                ConfigurationSource.ENVIRONMENT,
                ConfigurationSource.DEFAULT,
            ],
            ["setting", "environment", "default"],
        )

    def test_setting_type(self) -> None:
        self.assertEqual(
            [
                ConfigurationSettingType.ENUM,
                ConfigurationSettingType.INT,
                ConfigurationSettingType.DECIMAL,
                ConfigurationSettingType.STR,
                ConfigurationSettingType.URL,
                ConfigurationSettingType.DOMAIN,
                ConfigurationSettingType.SECRET,
            ],
            ["enum", "int", "decimal", "str", "url", "domain", "secret"],
        )


class ConfigurationLiveTest(TestCase):

    def setUp(self) -> None:
        TestCase.setUp(self)
        if not environ.get("OMNI_TEST_LIVE"):
            self.skipTest("no live omni instance configured")
        self.api = API()

    def test_configuration(self) -> None:
        result = self.api.get_configuration()
        flags = dict((flag["key"], flag) for flag in result["flags"])
        settings = dict((setting["key"], setting) for setting in result["settings"])
        sources = (
            ConfigurationSource.SETTING,
            ConfigurationSource.ENVIRONMENT,
            ConfigurationSource.DEFAULT,
        )
        types = (
            ConfigurationSettingType.ENUM,
            ConfigurationSettingType.INT,
            ConfigurationSettingType.DECIMAL,
            ConfigurationSettingType.STR,
            ConfigurationSettingType.URL,
            ConfigurationSettingType.DOMAIN,
            ConfigurationSettingType.SECRET,
        )

        self.assertNotEqual(len(flags), 0)
        for flag in flags.values():
            self.assertEqual(isinstance(flag["value"], bool), True)
            self.assertEqual(flag["source"] in sources, True)

        # the value of a secret setting (eg: the key of a service or the
        # salt of the passwords) is never returned, only its source, and
        # the value of any other one is a string, whatever its type (eg:
        # an int or a decimal), as the stub declares it
        self.assertNotEqual(len(settings), 0)
        for setting in settings.values():
            self.assertEqual(setting["type"] in types, True)
            self.assertEqual(setting["source"] in sources, True)
            if setting["secret"]:
                self.assertEqual(setting["value"], None)
            elif not setting["value"] == None:
                self.assertEqual(isinstance(setting["value"], str), True)
        threshold = settings["invoice-threshold"]
        self.assertEqual(threshold["type"], ConfigurationSettingType.DECIMAL)
        self.assertEqual(threshold["secret"], False)
        self.assertEqual(
            settings["colony-print-key"]["type"], ConfigurationSettingType.SECRET
        )
        self.assertEqual(settings["colony-print-key"]["secret"], True)
        self.assertEqual(settings["authentication.salt"]["secret"], True)
        self.assertEqual(settings["authentication.salt"]["value"], None)
