Ethereum Web3 Assignment Scripts
================================

This project contains Python scripts for Sepolia Ethereum tasks:
- ethereum_blocks.py
- ethereum_transactions.py
- ethereum_accounts.py
- ethereum_transaction_construction.py
- ethereum_erc20.py
- ethereum_events.py


1) Install Dependencies
-----------------------

From the project root:

1. Create virtual environment:
   python3 -m venv .venv

2. Activate virtual environment:
   source .venv/bin/activate

3. Install required packages:
   pip install -r requirements.txt


2) Set Up API Keys (.env)
-------------------------

Create a file named `.env` in the project root with:

INFURA_API_KEY=your_infura_api_key
ETHERSCAN_API_KEY=your_etherscan_api_key
ACCOUNT_STORE_PASSWORD=your_wallet_password

Notes:
- `INFURA_API_KEY` is required for all Sepolia RPC calls.
- `ETHERSCAN_API_KEY` is used by `ethereum_transactions.py`.
- `ACCOUNT_STORE_PASSWORD` is used by `ethereum_accounts.py` for keystore/mnemonic encryption.


3) Run Each Script
------------------

Run from the project root (with venv activated):

- Q6. Part A: Connecting to Ethereum and Reading Block Data
  python3 ethereum_blocks.py

- Q6. Part B: Reading Account Balances and Transaction Data
  python3 ethereum_transactions.py

- Q7. Part A: Account Creation and Key Management
  python3 ethereum_accounts.py

- Q7. Part B: Transaction Construction
  python3 ethereum_transaction_construction.py

- Q8. Part A: Reading Contract Data
  python3 ethereum_erc20.py

- Q8. Part B: Understanding Contract Events
  python3 ethereum_events.py


4) Expected Output
------------------

Each script prints its section headings and results directly to terminal.
`ethereum_accounts.py` also writes encrypted wallet JSON files.
