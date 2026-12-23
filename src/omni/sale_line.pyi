from typing import NotRequired

from .base import Base, BaseDelta, BaseReference
from .price import Price
from .merchandise import TransactionalMerchandise

class SaleLine(Base):
    quantity: float
    returned_quantity: float
    unit_vat: float
    vat_rate: float
    vat_rate_decimal: float
    unit_discount: float
    unit_discount_vat: float
    unit_price: Price
    unit_price_vat: float
    price_vat: float
    price: float
    merchandise: TransactionalMerchandise

class SaleLineDelta(BaseDelta):
    merchandise: BaseReference
    quantity: float
    unit_discount_vat: NotRequired[float]
