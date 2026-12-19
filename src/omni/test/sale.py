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
from os import environ
from unittest import TestCase
from unittest.mock import MagicMock, patch
from typing import TYPE_CHECKING

from omni import API, DocumentStatus, DocumentType, Flag, OperationType
from omni import PaymentState, Status, StockDeductionType

from .base import build_api, build_mock

if TYPE_CHECKING:
    from omni.sale import SalePayload


class SaleTest(TestCase):

    def setUp(self) -> None:
        TestCase.setUp(self)
        self.api = build_mock()

    def test_create_sale(self) -> None:
        payload: SalePayload = {
            "transaction": {
                "observations": "Gift wrapped",
                "sale_lines": [{"merchandise": {"object_id": 1}, "quantity": 1}],
                "primary_payment": {
                    "payment_lines": [
                        {
                            "amount": {"value": 10.0},
                            "payment_method": {"_class": "CashPayment"},
                        }
                    ]
                },
            },
            "customer": {"_parameters": {"type": "anonymous"}},
        }
        self.api.create_sale(payload)

        method, url, kwargs = self.api.requests[0]
        self.assertEqual(method, "POST")
        self.assertEqual(url, "http://localhost:8080/omni/sales.json")
        self.assertEqual(kwargs["data_j"], payload)

    def test_get_sale(self) -> None:
        api = build_api()
        api.session_id = "session"
        response = MagicMock()
        response.read.return_value = dumps(
            {
                "object_id": 1,
                "observations": "Gift wrapped",
                "primary_seller": {"object_id": 2, "name": "Bob"},
                "primary_payment": {
                    "object_id": 3,
                    "payment_lines": [
                        {
                            "object_id": 4,
                            "payment_method": {
                                "_class": "CardPayment",
                                "card_type": "visa",
                                "card_number": "************1537",
                            },
                        }
                    ],
                },
                "customer_returns": [
                    {"object_id": 5, "identifier": "CTR5", "price_vat": 10.6}
                ],
            }
        ).encode("utf-8")
        response.getcode.return_value = 200
        response.info.return_value = {"Content-Type": "application/json"}
        with patch("appier.http._resolve", return_value=response) as resolve:
            sale = api.get_sale(1)

        args = resolve.call_args[0]
        self.assertEqual(args[1], "GET")
        self.assertEqual(sale["observations"], "Gift wrapped")
        seller = sale.get("primary_seller")
        self.assertEqual(seller and seller["name"], "Bob")
        payment = sale.get("primary_payment")
        payment_lines = (payment and payment.get("payment_lines")) or []
        self.assertEqual(len(payment_lines), 1)
        payment_method = payment_lines[0].get("payment_method")
        self.assertEqual(payment_method and payment_method["_class"], "CardPayment")
        self.assertEqual(
            payment_method and payment_method.get("card_number"), "************1537"
        )
        customer_returns = sale.get("customer_returns") or []
        self.assertEqual(len(customer_returns), 1)
        self.assertEqual(customer_returns[0]["identifier"], "CTR5")
        self.assertEqual(customer_returns[0]["price_vat"], 10.6)

        sale = self.api.get_sale(2)

        method, url, _kwargs = self.api.requests[0]
        self.assertEqual(method, "GET")
        self.assertEqual(url, "http://localhost:8080/omni/sales/2.json")
        self.assertEqual(sale.get("primary_payment"), None)
        self.assertEqual(sale.get("customer_returns"), None)

    def test_issue_invoice_sale(self) -> None:
        self.api.issue_invoice_sale(1)

        method, url, kwargs = self.api.requests[0]
        self.assertEqual(method, "POST")
        self.assertEqual(url, "http://localhost:8080/omni/sales/1/issue_invoice.json")
        self.assertEqual(kwargs["data_j"], dict(metadata=None))

    def test_list_sales(self) -> None:
        self.api.list_sales(object={"find_d": ["description:test"], "limit": 5})

        method, url, kwargs = self.api.requests[0]
        self.assertEqual(method, "GET")
        self.assertEqual(url, "http://localhost:8080/omni/sales.json")
        self.assertEqual(kwargs["start_record"], 0)
        self.assertEqual(kwargs["number_records"], 5)
        self.assertEqual(kwargs["filters[]"], ["description:test:"])

    def test_list_sales_seller(self) -> None:
        api = build_api()
        api.session_id = "session"
        response = MagicMock()
        response.read.return_value = dumps(
            [
                {"object_id": 1, "primary_seller": {"object_id": 2, "name": "Bob"}},
                {"object_id": 3, "primary_seller": None},
            ]
        ).encode("utf-8")
        response.getcode.return_value = 200
        response.info.return_value = {"Content-Type": "application/json"}
        with patch("appier.http._resolve", return_value=response) as resolve:
            sales = api.list_sales(number_records=2)

        args = resolve.call_args[0]
        self.assertEqual(args[1], "GET")
        self.assertEqual(len(sales), 2)
        seller = sales[0].get("primary_seller")
        self.assertEqual(seller and seller["object_id"], 2)
        self.assertEqual(seller and seller["name"], "Bob")
        self.assertEqual(sales[1].get("primary_seller"), None)

    def test_stats_sales(self) -> None:
        self.api.stats_sales(store_id="21,29", has_global=True)

        method, url, kwargs = self.api.requests[0]
        self.assertEqual(method, "GET")
        self.assertEqual(url, "http://localhost:8080/omni/sale_snapshots/stats.json")
        self.assertEqual(kwargs["store_id"], "21,29")
        self.assertEqual(kwargs["has_global"], True)


class SaleLiveTest(TestCase):

    def setUp(self) -> None:
        TestCase.setUp(self)
        if not environ.get("OMNI_TEST_LIVE"):
            self.skipTest("no live omni instance configured")
        self.api = API()

    def test_checkout(self) -> None:
        merchandise = self.api.list_store_merchandise(number_records=30)
        sellable = [
            item
            for item in merchandise
            if (item.get("stock_on_hand") or 0) > 0 and item.get("retail_price")
        ]
        item = sellable[0]
        retail_price = item["retail_price"] or 0.0
        self.assertNotEqual(retail_price, 0.0)

        payload: SalePayload = {
            "transaction": {
                "observations": "Gift wrapped",
                "sale_lines": [
                    {"merchandise": {"object_id": item["object_id"]}, "quantity": 1}
                ],
                "primary_payment": {
                    "payment_lines": [
                        {
                            "amount": {"value": retail_price},
                            "payment_method": {"_class": "CashPayment"},
                        }
                    ]
                },
            },
            "customer": {"_parameters": {"type": "anonymous"}},
        }
        sale = self.api.create_sale(payload)
        self.assertEqual(sale["payment_state"], PaymentState.PAID)
        self.assertEqual(sale["type"], OperationType.BUSINESS_TO_CONSUMER)
        self.assertEqual(sale["stock_deduction_type"], StockDeductionType.STOCK_ON_HAND)
        self.assertEqual(sale["status"], Status.ENABLED)
        self.assertNotEqual(sale["object_id"], None)
        self.assertNotEqual(sale["extended_identifier"], None)

        full = self.api.get_sale(sale["object_id"])
        self.assertEqual(full["customer"], None)
        self.assertEqual(full["observations"], "Gift wrapped")
        self.assertAlmostEqual(full["price_vat"], retail_price, places=2)
        lines = full.get("sale_lines") or []
        self.assertEqual(len(lines), 1)
        self.assertEqual(lines[0]["merchandise"]["object_id"], item["object_id"])
        self.assertEqual(lines[0]["quantity"], 1.0)
        self.assertAlmostEqual(lines[0]["unit_price_vat"], retail_price, places=2)
        self.assertEqual(full.get("customer_returns"), [])
        payment = full.get("primary_payment")
        payment_lines = (payment and payment.get("payment_lines")) or []
        self.assertEqual(len(payment_lines), 1)
        payment_method = payment_lines[0].get("payment_method")
        self.assertEqual(payment_method and payment_method["_class"], "CashPayment")

        invoice = self.api.issue_invoice_sale(sale["object_id"])
        self.assertEqual(invoice["signed"], Flag.YES)
        self.assertEqual(invoice["document_status"], DocumentStatus.COMPLETED)
        self.assertEqual(invoice["document_type"], DocumentType.OUTBOUND)
        self.assertEqual(invoice["digest_document_type"], "FT")
        self.assertEqual(invoice["operation_code"], sale["extended_identifier"])
        self.assertAlmostEqual(invoice["price"], retail_price, places=2)

        receipt = self.api.ensure_receipt_sale(sale["object_id"])
        self.assertEqual(receipt["signed"], Flag.YES)
        self.assertNotEqual(receipt["extended_identifier"], None)

        vat = self.api.vat_sale(sale["object_id"])
        vat_items = vat["vat_list"] or []
        self.assertNotEqual(len(vat_items), 0)
        for vat_item in vat_items:
            self.assertAlmostEqual(
                vat_item["price"] + vat_item["vat"],
                vat_item["retail_price"],
                places=2,
            )

        stats = self.api.stats_sales(has_global=True)
        self.assertEqual("-1" in stats, True)
        totals = stats["-1"]["totals"]
        self.assertEqual(totals["number_sales"]["value"] >= 1, True)
        for _store_id, store_stats in stats.items():
            self.assertEqual(len(store_stats["number_sales"]), 7)
