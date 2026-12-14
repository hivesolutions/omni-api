from typing import NotRequired, Sequence

from .base import Base
from .price import Price
from .payment import Payment
from .customer import Customer
from .employee import Employee
from .operation import Operation
from .contactable import Contactable

class ReturnReason(Base):
    identifier: str
    observations: str | None

class Return(Operation):
    vat: float
    discount: float | None
    discount_vat: float | None
    price: Price
    price_vat: float
    customer: NotRequired[Customer | None]
    return_site: NotRequired[Contactable | None]
    primary_return_processor: NotRequired[Employee | None]
    sale: NotRequired[Operation]
    primary_payment: NotRequired[Payment | None]
    return_reason: NotRequired[ReturnReason | None]

class ReturnAPI(object):
    def list_returns(self, *args, **kwargs) -> Sequence[Return]: ...
    def self_returns(self, *args, **kwargs) -> Sequence[Return]: ...
