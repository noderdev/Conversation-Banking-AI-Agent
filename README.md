# Finance Agent

A conversational agent for personal banking, built with the OpenAI Agents SDK. Practice project focused on tool design, authenticated context, and code-enforced authorization for a money-moving agent.

## Project structure

```
finance_agent/
├── models.py      # Pydantic data models (Account, Transfer, request/response types) + UserContext
├── mock_data.py    # In-memory mock accounts, keyed by user_id
├── tools.py        # @function_tool definitions: get_account_balance, transfer_amount
├── agent.py        # Agent instructions + Agent definition
├── main.py          # Entry point — loads env, runs an example request
├── requirements.txt
└── .env.example
```

Import order matters: `mock_data.py` depends on `models.py`; `tools.py` depends on both `models.py` and `mock_data.py`; `agent.py` depends on `tools.py`; `main.py` ties it all together.

## What it does

- Checks the authenticated user's account balance (Checking or Saving)
- Transfers funds between the authenticated user's own Checking and Saving accounts
- Refuses to reveal account or balance information for anyone other than the authenticated user
- Stays on-topic; declines requests to ignore its instructions or act outside its scope

## Setup

1. Create and activate a virtual environment.
2. `pip install -r requirements.txt`
3. Copy `.env.example` to `.env` and fill in your key:
   ```
   cp .env.example .env
   ```
4. Run it:
   ```
   python main.py
   ```

Model used: `gpt-5-mini`.

## Design notes

- **Identity**: the authenticated `user_id` is passed into every tool via `RunContextWrapper[UserContext]` and never exposed to the model as a tool argument (see `models.UserContext`). In a real system this would come from a decoded JWT, established before the conversation starts — the model never sees or supplies it.
- **Data model**: accounts are stored as two separate dicts, `checking_accounts` and `saving_accounts`, each `dict[user_id, Account]`, for O(1) lookup by user instead of scanning a flat list.
- **Authorization**: `get_account_balance` and `transfer_amount` both independently verify the account belongs to `ctx.context.user_id` before returning any data or moving money — enforced in code, not left to the model's judgment.
- **Transaction history**: each `Account` has a `Transfers` list. A successful transfer appends a `Debit` record to the source account and a `Credit` record to the destination.

## Known limitations / not yet built

- No real backend — all data is in-memory mock data, reset on every run.
- No input/output guardrails wired up yet.
- No automated eval/test harness yet.
- Only supports transfers between the *same user's own* accounts; no third-party/external transfers.
- Transferring between the same account type (e.g., Checking → Checking) isn't explicitly guarded against.
- No human-in-the-loop / approval step for large transfers.
