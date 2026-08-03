from typing import Literal

from agents import RunContextWrapper, function_tool

from mock_data import checking_accounts, saving_accounts
from models import AccountBalanceReponse, Transfer, TransferRequest, TransferResponse


@function_tool
def transfer_amount(ctx: RunContextWrapper, transferRequest: TransferRequest) -> TransferResponse:
    """
    Transfers a specified amount between the authenticated user's own Checking and Saving accounts.

    Args:
    transferRequest: contains from_account_type (source), to_account_type (destination), and amount to transfer.

    Output:
    TransferResponse - is_success indicates whether the transfer completed; reason explains the
    outcome (e.g. insufficient balance, invalid request, or confirmation of a successful transfer).
    """

    accounts_by_type = {"Checking": checking_accounts, "Saving": saving_accounts}
    from_account = accounts_by_type[transferRequest.from_account_type].get(ctx.context.user_id)
    to_account = accounts_by_type[transferRequest.to_account_type].get(ctx.context.user_id)

    if from_account is None:
        return TransferResponse(is_success=False, reason="Invalid request")

    if from_account.balance < transferRequest.amount:
        return TransferResponse(is_success=False, reason="Insufficient amount")

    from_account.balance -= transferRequest.amount
    to_account.balance += transferRequest.amount

    from_account.Transfers.append(
        Transfer(
            transfer_type="Debit",
            amount_transfered=transferRequest.amount,
            description=f"Transfer to {transferRequest.to_account_type}",
            user_id=ctx.context.user_id,
        )
    )
    to_account.Transfers.append(
        Transfer(
            transfer_type="Credit",
            amount_transfered=transferRequest.amount,
            description=f"Transfer from {transferRequest.from_account_type}",
            user_id=ctx.context.user_id,
        )
    )

    return TransferResponse(
        is_success=True,
        reason=f"Amount successfully transferred from {transferRequest.from_account_type} to {transferRequest.to_account_type}",
    )


@function_tool
def get_account_balance(ctx: RunContextWrapper, account_type: Literal["Checking", "Saving"]) -> AccountBalanceReponse:
    """
    Get the account balance for user's checking or savings account

    Args:
    account_type - Checking or Saving

    Output:
    AccountBalanceReponse - Balance of the given account, found which tells if the account was found, reason explaining the found value
    """

    accounts_by_type = {"Checking": checking_accounts, "Saving": saving_accounts}
    account = accounts_by_type[account_type].get(ctx.context.user_id)

    if account is None:
        return AccountBalanceReponse(balance=None, found=False, reason="Invalid Request")

    return AccountBalanceReponse(balance=account.balance, found=True, reason="Account Information Found")
