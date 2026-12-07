from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class KmsKey(SdkBaseModel):
    """Exactly one member is set."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """KMS Key Arn."""

    kms_alias_arn: Optional[str] = Field(default=UNSET, alias="kmsAliasArn")
    """KMS Alias Arn."""

    kms_alias_name: Optional[str] = Field(default=UNSET, alias="kmsAliasName")
    """KMS Alias Name."""


class KmsKeyDict(TypedDict):
    kms_key_arn: NotRequired[str]
    kms_alias_arn: NotRequired[str]
    kms_alias_name: NotRequired[str]
