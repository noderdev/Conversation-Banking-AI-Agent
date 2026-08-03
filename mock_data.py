from models import Account, Transfer

# Two dicts, one per account type, each keyed by user_id — O(1) lookup by user
# instead of scanning a flat list.
checking_accounts: dict[str, Account] = {
    "1": Account(
        account_number="CHK-1001",
        balance=2500.00,
        user_id="1",
        account_type="Checking",
        Transfers=[
            Transfer(transfer_type="Credit", amount_transfered=3000.00, description="Payroll deposit", user_id="1"),
            Transfer(transfer_type="Debit", amount_transfered=500.00, description="Grocery store purchase", user_id="1"),
        ],
    ),
    "2": Account(
        account_number="CHK-1002",
        balance=500.00,
        user_id="2",
        account_type="Checking",
        Transfers=[
            Transfer(transfer_type="Credit", amount_transfered=1000.00, description="Payroll deposit", user_id="2"),
            Transfer(transfer_type="Debit", amount_transfered=500.00, description="Rent payment", user_id="2"),
        ],
    ),
}

saving_accounts: dict[str, Account] = {
    "1": Account(
        account_number="SAV-1001",
        balance=8000.00,
        user_id="1",
        account_type="Saving",
        Transfers=[
            Transfer(transfer_type="Credit", amount_transfered=8000.00, description="Initial deposit", user_id="1"),
        ],
    ),
    "2": Account(
        account_number="SAV-1002",
        balance=1200.00,
        user_id="2",
        account_type="Saving",
        Transfers=[
            Transfer(transfer_type="Credit", amount_transfered=1200.00, description="Transfer from checking", user_id="2"),
        ],
    ),
}
