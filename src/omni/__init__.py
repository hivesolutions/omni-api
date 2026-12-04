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

__copyright__ = "Copyright (c) 2008-2024 Hive Solutions Lda."
""" The copyright for the module """

__license__ = "Apache License, Version 2.0"
""" The license for the module """

from . import address
from . import base
from . import brand
from . import class_
from . import company
from . import configuration
from . import consignment
from . import consignment_line
from . import consignment_out
from . import consignment_slip
from . import contact_information
from . import contactable
from . import credit_note
from . import currency_value
from . import customer
from . import document
from . import employee
from . import entity
from . import errors
from . import export
from . import export_util
from . import family
from . import identifiable
from . import inventory_check
from . import inventory_line
from . import invoice
from . import media
from . import merchandise
from . import merchandise_rule
from . import models
from . import money_sale_slip
from . import named
from . import oauth_token
from . import operation
from . import payment
from . import person
from . import price
from . import product
from . import purchase
from . import purchase_line
from . import receipt
from . import repair
from . import repair_operation
from . import repair_slip
from . import return_
from . import role
from . import saft_pt
from . import sale
from . import sale_line
from . import sale_order
from . import sale_snapshot
from . import script
from . import service
from . import signed_document
from . import status
from . import stock_adjustment
from . import store
from . import sub_class
from . import sub_product
from . import supplier
from . import supplier_bill
from . import system_company
from . import transfer
from . import transfer_line
from . import user
from . import util
from . import value
from . import warehouse
from . import web
from . import workflow_message
from . import workflow_operation

from .models import *
from .base import BASE_URL, API, Base, BaseDelta, Status, Flag
from .brand import BrandAPI, Brand, BrandDelta, BrandPayload
from .class_ import ClassAPI, Class, ClassDelta, ClassPayload
from .configuration import (
    ConfigurationAPI,
    ConfigurationSource,
    ConfigurationSettingType,
    Configuration,
    ConfigurationFlag,
    ConfigurationSetting,
)
from .consignment import ConsignmentAPI, ConsignmentState
from .consignment_out import ConsignmentOutAPI
from .consignment_slip import ConsignmentSlipAPI
from .contactable import Contactable
from .credit_note import CreditNoteAPI
from .customer import CustomerAPI, Customer, CustomerPerson, PhysicalSignature
from .document import DocumentAPI, DocumentStatus, DocumentType
from .employee import EmployeeAPI
from .entity import EntityAPI
from .errors import OmniError
from .export import (
    ExportAPI,
    ExportSchema,
    ExportEntity,
    ExportChanges,
    ExportDigests,
    ExportPairs,
    ExportEntities,
    ExportTotals,
)
from .export_util import FUNCS, get_field, open_export
from .family import FamilyAPI, Family, FamilyDelta, FamilyPayload
from .identifiable import IdentifiableAPI
from .inventory_check import InventoryCheckAPI
from .inventory_line import InventoryLineAPI
from .invoice import InvoiceAPI
from .media import MediaAPI, MediaVisibility
from .merchandise import MerchandiseAPI, Sellable, Stockable, PricingType
from .merchandise_rule import (
    MerchandiseRuleAPI,
    MerchandiseRule,
    MerchandiseRuleDelta,
    MerchandiseRulePayload,
    MerchandiseRuleTarget,
)
from .money_sale_slip import MoneySaleSlipAPI
from .named import Named
from .oauth_token import (
    OauthTokenAPI,
    OauthTokenExpiration,
    OauthTokenAuthorized,
    OauthToken,
    OauthTokenRevealed,
    OauthTokenDelta,
    OauthTokenAclEntry,
    OauthTokenPayload,
)
from .operation import OperationType
from .payment import PaymentType, PaymentArea, PaymentState
from .person import Gender
from .product import ProductAPI
from .purchase import PurchaseAPI
from .receipt import ReceiptAPI
from .repair import RepairAPI
from .repair_operation import (
    RepairOperationAPI,
    RepairOperationState,
    RepairType,
    RepairPriority,
)
from .return_ import ReturnAPI
from .role import RoleAPI, AclEntry, Role, RoleDelta, RolePayload
from .saft_pt import SaftPtAPI, SaftPtReport, SaftPtReportDelta, SaftPtReportPayload
from .sale_order import SaleOrderAPI
from .sale_snapshot import SaleSnapshotAPI
from .sale import (
    SaleAPI,
    Sale,
    StockDeductionType,
    VatExemption,
    ReturnState,
    SaleCustomerType,
)
from .script import ScriptAPI, Script, ScriptDelta, ScriptPayload, ScriptTask
from .signed_document import SignedDocumentAPI
from .status import StatusAPI
from .stock_adjustment import StockAdjustmentAPI
from .store import StoreAPI, Physical
from .sub_class import SubClassAPI, SubClass, SubClassDelta, SubClassPayload
from .sub_product import SubProductAPI
from .supplier import SupplierAPI
from .supplier_bill import (
    SupplierBillAPI,
    SupplierBill,
    SupplierBillPayload,
    SupplierBillPayment,
    SupplierBillPaymentPayload,
    SupplierBillState,
    SupplierBillPaymentType,
)
from .system_company import SystemCompanyAPI
from .task import TaskState, Task, TaskDelta
from .transfer import TransferAPI, TransferState
from .user import UserAPI, UserType, AclValue
from .util import format_places, filter_args
from .warehouse import WarehouseAPI, Warehouse, WarehouseDelta, WarehousePayload
from .web import WebAPI
from .workflow_message import WorkflowMessage, WorkflowMessagePayload

from .export_util import export as export_do
