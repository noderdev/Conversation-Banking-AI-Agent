from typing import Literal

from pydantic import BaseModel


class Transfer(BaseModel):
    transfer_type: Literal["Credit", "Debit"]
    amount_transfered: float
    description: str
    user_id: str


class Account(BaseModel):
    account_number: str
    balance: float
    user_id: str
    account_type: Literal["Checking", "Saving"]
    Transfers: list[Transfer]


class AccountBalanceReponse(BaseModel):
    balance: float | None
    found: bool
    reason: str


class TransferRequest(BaseModel):
    from_account_type: Literal["Checking", "Saving"]
    to_account_type: Literal["Checking", "Saving"]
    amount: float


class TransferResponse(BaseModel):
    is_success: bool
    reason: str


class UserContext:
    def __init__(self, user_id: str):
        self.user_id = user_id
