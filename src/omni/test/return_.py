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

from json import dumps
from unittest import TestCase
from unittest.mock import MagicMock, patch

from .base import build_api, build_mock


class ReturnTest(TestCase):

    def setUp(self) -> None:
        TestCase.setUp(self)
        self.api = build_mock()

    def test_list_returns(self) -> None:
        self.api.list_returns(number_records=3)

        method, url, kwargs = self.api.requests[0]
        self.assertEqual(method, "GET")
        self.assertEqual(url, "http://localhost:8080/omni/returns.json")
        self.assertEqual(kwargs["number_records"], 3)

    def test_list_returns_relations(self) -> None:
        api = build_api()
        api.session_id = "session"
        response = MagicMock()
        response.read.return_value = dumps(
            [
                {
                    "object_id": 1,
                    "identifier": "CTR1",
                    "observations": "Wrong size",
                    "price_vat": 10.6,
                    "price": {"value": 8.62, "currency": "EUR"},
                    "customer": {"object_id": 2, "name": "Ana"},
                    "return_site": {"object_id": 3, "name": "Lisboa"},
                    "primary_return_processor": {"object_id": 4, "name": "Bob"},
                    "sale": {"object_id": 5, "identifier": "STR5"},
                },
                {
                    "object_id": 6,
                    "identifier": "CTR6",
                    "observations": None,
                    "price_vat": 4.0,
                    "price": {"value": 3.25, "currency": "EUR"},
                    "customer": None,
                    "return_site": None,
                    "primary_return_processor": None,
                    "sale": {"object_id": 7, "identifier": "STR7"},
                },
            ]
        ).encode("utf-8")
        response.getcode.return_value = 200
        response.info.return_value = {"Content-Type": "application/json"}
        with patch("appier.http._resolve", return_value=response) as resolve:
            returns = api.list_returns(number_records=2)

        args = resolve.call_args[0]
        self.assertEqual(args[1], "GET")
        self.assertEqual(len(returns), 2)
        self.assertEqual(returns[0]["identifier"], "CTR1")
        self.assertEqual(returns[0]["observations"], "Wrong size")
        self.assertEqual(returns[0]["price"]["value"], 8.62)
        self.assertEqual(returns[0]["price_vat"], 10.6)
        customer = returns[0].get("customer")
        self.assertEqual(customer and customer["name"], "Ana")
        return_site = returns[0].get("return_site")
        self.assertEqual(return_site and return_site["name"], "Lisboa")
        processor = returns[0].get("primary_return_processor")
        self.assertEqual(processor and processor["name"], "Bob")
        sale = returns[0].get("sale")
        self.assertEqual(sale and sale["identifier"], "STR5")
        self.assertEqual(returns[1]["observations"], None)
        self.assertEqual(returns[1].get("customer"), None)
        self.assertEqual(returns[1].get("return_site"), None)
        self.assertEqual(returns[1].get("primary_return_processor"), None)

    def test_self_returns(self) -> None:
        self.api.self_returns()

        method, url, _kwargs = self.api.requests[0]
        self.assertEqual(method, "GET")
        self.assertEqual(url, "http://localhost:8080/omni/returns/self.json")
