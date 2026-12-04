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

OauthTokenAuthorizedT = Literal[1, 2]

class OauthTokenAuthorized:
    UNAUTHORIZED: Literal[1] = ...
    AUTHORIZED: Literal[2] = ...

class OauthToken(Base):
    name: str | None
    note: str | None
    scope: str
    expires_in: int | None
    expiration_date: float | None
    redirect_uri: str | None
    authorized: OauthTokenAuthorizedT
    authorization_code_date: float
    acl_entries: NotRequired[Sequence[AclEntry]]
    _user: BaseUser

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
    expiration_date: NotRequired[float]
    acl_entries: Sequence[OauthTokenAclEntry]

class OauthTokenAPI(object):
    def list_oauth_tokens(self, *args, **kwargs) -> Sequence[OauthToken]: ...
    def create_oauth_token(self, payload: OauthTokenPayload) -> OauthTokenRevealed: ...
    def get_oauth_token(self, object_id: int) -> OauthToken: ...
    def delete_oauth_token(self, object_id: int) -> None: ...
    def regenerate_oauth_token(self, object_id: int) -> OauthTokenRevealed: ...
