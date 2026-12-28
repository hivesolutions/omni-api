from typing import NotRequired, Sequence

from .base import Base, BaseDelta

class JobTitle(Base):
    name: str

class JobTitleDelta(BaseDelta):
    name: NotRequired[str]

class JobTitlePayload(BaseDelta):
    job_title: JobTitleDelta

class JobTitleAPI(object):
    def list_job_titles(self, *args, **kwargs) -> Sequence[JobTitle]: ...
    def create_job_title(self, payload: JobTitlePayload) -> JobTitle: ...
    def get_job_title(self, object_id: int) -> JobTitle: ...
    def update_job_title(
        self, object_id: int, payload: JobTitlePayload
    ) -> JobTitle: ...
