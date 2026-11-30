# Confirmation numbers (December 2026).

from typing import Optional

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["Confirmation", "ConfirmationResponse"]


class Confirmation(BaseModel):
    """The signed record behind a confirmation number."""

    confirmation_number: str
    """The confirmation number, `VS-` (or `VS-TEST-` for a test key) and three groups of four."""

    issued_at: Optional[str] = None
    """When the number was issued (UTC, ISO 8601 with microseconds)."""

    account_id: Optional[int] = None
    """Your account's id."""

    request_id: Optional[str] = None
    """The checking request's id, as its `X-Request-Id` header gave it."""

    test: Optional[bool] = None
    """Whether a test key made the check."""

    kind: Optional[str] = None
    """`vat` or `eori`."""

    number: Optional[str] = None
    """The number checked, with its country code."""

    requester_number: Optional[str] = None
    """The requester VAT number sent with the check, if any."""

    valid: Optional[bool] = None
    """The answer: whether the number was valid."""

    company_name: Optional[str] = None
    """The company name as the answer gave it."""

    company_address: Optional[str] = None
    """The company address as the answer gave it."""

    consultation_number: Optional[str] = None
    """The official consultation number, when the check had one."""

    source: Optional[str] = None
    """Which official service answered, such as `vies` or `gb`."""

    method: Optional[str] = None
    """How the source was reached, where recorded."""

    register_: Optional[str] = FieldInfo(alias="register", default=None)
    """The national register that answered, where one did (`register` in the API)."""

    register_version: Optional[str] = None
    """The date of the register's copy that answered, where one did."""

    source_answered_at: Optional[str] = None
    """When the source gave the answer (UTC, ISO 8601 with microseconds)."""

    served_from_cache: Optional[bool] = None
    """Whether the answer was served from a recent answer instead of a fresh call."""

    match_result: Optional[str] = None
    """The overall company details match result, when the check sent `match_` details."""

    key_version: Optional[int] = None
    """The version of the signing key."""

    format: Optional[int] = None
    """The record's format version."""

    account_commitment: Optional[str] = None
    """Format 2: the salted digest of the account link."""

    account_salt: Optional[str] = None
    """Format 2: the salt of the account link (base64)."""

    company_digest: Optional[str] = None
    """Format 2: the salted digest of the company name and address."""

    company_salt: Optional[str] = None
    """Format 2: the salt of the company details (base64); null once they were removed."""

    digest: Optional[str] = None
    """The SHA-256 of the signed record (hex)."""

    signature: Optional[str] = None
    """The Ed25519 signature of the digest (base64)."""

    intact: Optional[bool] = None
    """Whether the stored record still matches its signature."""


class ConfirmationResponse(BaseModel):
    code: int

    data: Confirmation

    success: bool
