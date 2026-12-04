from typing import Literal, NotRequired, Sequence, TypedDict

from .base import Base, BaseDelta
from .role import AclEntry
from .user import AclValueT, BaseUser

OauthTokenExpirationT = Literal["month", "quarter", "year", "date", "never"]

class OauthTokenExpiration:
    MONTH: Literal["month"] = ...
    QUARTER: Literal["quarter"] = ...
    YEAR: Literal["year"] = ...
    DATE: Literal["date"] = ...
    NEVER: Literal["never"] = ...

class OauthToken(Base):
    name: str | None
    note: str | None
    scope: str
    expiration_date: float | None
    acl_entries: NotRequired[Sequence[AclEntry]]
    _user: NotRequired[BaseUser]

class OauthTokenRevealed(OauthToken):
    access_token: str

class OauthTokenDelta(BaseDelta):
    name: str
    note: NotRequired[str | None]

class OauthTokenAclEntry(TypedDict):
    name: str
    value: AclValueT

class OauthTokenPayload(BaseDelta):
    oauth_access_token: OauthTokenDelta
    expiration: NotRequired[OauthTokenExpirationT]
    expiration_date: NotRequired[int]
    acl_entries: Sequence[OauthTokenAclEntry]

class OauthTokenAPI(object):
    def list_oauth_tokens(self, *args, **kwargs) -> Sequence[OauthToken]: ...
    def create_oauth_token(self, payload: OauthTokenPayload) -> OauthTokenRevealed: ...
    def get_oauth_token(self, object_id: int) -> OauthToken: ...
    def delete_oauth_token(self, object_id: int) -> None: ...
    def regenerate_oauth_token(self, object_id: int) -> OauthTokenRevealed: ...
