from typing import NotRequired, Sequence, TypedDict

from .base import BaseDelta, BaseReference, EmptyReference
from .person import Person, PersonDelta
from .job_title import JobTitle
from .identifiable import Identifiable, IdentifiableDelta

class EmployeeManager(TypedDict):
    _class: str
    object_id: int
    representation: str | None

class Employee(Person, Identifiable):
    job_title: NotRequired[JobTitle | None]
    job_title_name: str | None
    manager: NotRequired[EmployeeManager | None]
    manager_representation: str | None

class EmployeeDelta(PersonDelta, IdentifiableDelta):
    job_title: NotRequired[BaseReference | EmptyReference]
    manager: NotRequired[BaseReference | EmptyReference]

class EmployeePayload(BaseDelta):
    employee: EmployeeDelta

class EmployeeAPI(object):
    def list_employees(self, *args, **kwargs) -> Sequence[Employee]: ...
    def create_employee(self, payload: EmployeePayload) -> Employee: ...
    def get_employee(self, object_id: int) -> Employee: ...
    def update_employee(self, object_id: int, payload: EmployeePayload) -> Employee: ...
    def self_employee(self) -> Employee: ...
    def stats_employee(
        self,
        date: float | None = ...,
        unit: str = ...,
        span: int = ...,
        store_id: int | str | None = ...,
        employee_id: int | None = ...,
        has_global: bool | None = ...,
        output: str = ...,
    ) -> dict: ...
