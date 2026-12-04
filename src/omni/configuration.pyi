from typing import Literal, Sequence, TypedDict

ConfigurationSourceT = Literal["setting", "environment", "default"]

class ConfigurationSource:
    SETTING: Literal["setting"] = ...
    ENVIRONMENT: Literal["environment"] = ...
    DEFAULT: Literal["default"] = ...

ConfigurationSettingTypeT = Literal[
    "enum", "int", "decimal", "str", "url", "domain", "secret"
]

class ConfigurationSettingType:
    ENUM: Literal["enum"] = ...
    INT: Literal["int"] = ...
    DECIMAL: Literal["decimal"] = ...
    STR: Literal["str"] = ...
    URL: Literal["url"] = ...
    DOMAIN: Literal["domain"] = ...
    SECRET: Literal["secret"] = ...

class Configuration(TypedDict):
    flags: Sequence[ConfigurationFlag]
    settings: Sequence[ConfigurationSetting]

class ConfigurationFlag(TypedDict):
    key: str
    value: bool
    source: ConfigurationSourceT

class ConfigurationSetting(TypedDict):
    key: str
    type: ConfigurationSettingTypeT
    value: str | None
    source: ConfigurationSourceT
    secret: bool

class ConfigurationAPI(object):
    def get_configuration(self) -> Configuration: ...
