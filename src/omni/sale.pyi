from typing import Any, Literal, Mapping, NotRequired, Sequence, TypedDict

from .base import BaseDelta, BaseReference
from .price import Price
from .invoice import Invoice
from .payment import Payment, PaymentStateT, PaymentDelta
from .receipt import Receipt
from .return_ import Return
from .customer import Customer
from .employee import Employee
from .operation import Operation, OperationDelta, VatItem
from .sale_line import SaleLine, SaleLineDelta
from .sale_snapshot import SaleStats
from .money_sale_slip import MoneySaleSlip

StockDeductionTypeT = Literal[1, 2, 3]
VatExemptionT = Literal[1, 2, 3]
ReturnStateT = Literal[1, 2]
SaleCustomerTypeT = Literal["new", "existing", "anonymous"]

class StockDeductionType:
    NO_DEDUCTION: Literal[1] = ...
    STOCK_ON_HAND: Literal[2] = ...
    RESERVED_STOCK: Literal[3] = ...

class VatExemption:
    NO_EXEMPTION: Literal[1] = ...
    NORMAL_EXEMPTION: Literal[2] = ...
    UNKNOWN: Literal[3] = ...

class ReturnState:
    RETURNABLE: Literal[1] = ...
    NON_RETURNABLE: Literal[2] = ...

class SaleCustomerType:
    NEW: Literal["new"] = ...
    EXISTING: Literal["existing"] = ...
    ANONYMOUS: Literal["anonymous"] = ...

class Sale(Operation):
    stock_deduction_type: StockDeductionTypeT
    financial_discount: float | None
    financial_discount_vat: float | None
    exemption: float
    bail: float
    vat: float
    discount: float
    discount_vat: float
    global_discount_vat: float
    voucher_discount_vat: float
    vat_exemption: VatExemptionT
    vat_exemption_code: str | None
    payment_state: PaymentStateT
    return_state: ReturnStateT
    price: Price
    price_vat: float
    no_discount_price_vat: float
    customer: Customer | None
    primary_seller: NotRequired[Employee | None]
    primary_payment: NotRequired[Payment | None]
    customer_returns: NotRequired[Sequence[Return]]
    sale_lines: NotRequired[Sequence[SaleLine]]

class SaleVat(TypedDict):
    vat_list: Sequence[VatItem] | None

class SaleCustomerParameters(TypedDict):
    type: SaleCustomerTypeT

class SaleCustomer(BaseDelta):
    _parameters: SaleCustomerParameters
    object_id: NotRequired[int]
    name: NotRequired[str]
    surname: NotRequired[str | None]
    tax_number: NotRequired[str | None]

class SaleDelta(OperationDelta):
    stock_deduction_type: NotRequired[StockDeductionTypeT]
    owner: NotRequired[BaseReference]
    primary_seller: NotRequired[BaseReference]
    sale_lines: Sequence[SaleLineDelta]
    primary_payment: PaymentDelta
    _parameters: NotRequired[Mapping[str, Any]]

class SalePayload(BaseDelta):
    transaction: SaleDelta
    customer: SaleCustomer
    lines: NotRequired[Sequence[SaleLineDelta]]

class SaleAPI(object):
    def list_sales(self, *args, **kwargs) -> Sequence[Sale]: ...
    def create_sale(self, payload: SalePayload) -> Sale: ...
    def get_sale(self, object_id: int) -> Sale: ...
    def vat_sale(self, object_id: int) -> SaleVat: ...
    def issue_money_sale_slip_sale(
        self, object_id: int, metadata: Mapping[str, Any] = ...
    ) -> MoneySaleSlip: ...
    def issue_invoice_sale(
        self, object_id: int, metadata: Mapping[str, Any] | None = ...
    ) -> Invoice: ...
    def issue_receipt_sale(
        self, object_id: int, metadata: Mapping[str, Any] | None = ...
    ) -> Receipt: ...
    def ensure_receipt_sale(
        self, object_id: int, metadata: Mapping[str, Any] | None = ...
    ) -> Receipt: ...
    def self_sales(self, *args, **kwargs) -> Sequence[Sale]: ...
    def stats_sales(
        self,
        date: float | None = ...,
        unit: str = ...,
        span: int = ...,
        store_id: int | str | None = ...,
        has_global: bool | None = ...,
        output: str = ...,
    ) -> Mapping[str, SaleStats]: ...
