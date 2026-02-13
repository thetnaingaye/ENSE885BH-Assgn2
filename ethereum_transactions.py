#!/usr/bin/env python3
"""
Question 6: Interacting with Ethereum Using Web3.py (20 points)
Part B: Reading Account Balances and Transaction Data (12 points)
"""

import os
from dotenv import load_dotenv
import time

from web3 import Web3
import requests

load_dotenv()  # loading env variable

INFURA_API_KEY = os.getenv("INFURA_API_KEY")
ETHERSCAN_API_KEY = os.getenv("ETHERSCAN_API_KEY")
SEPOLIA_ENDPOINT = f"https://sepolia.infura.io/v3/{INFURA_API_KEY}"
ETHERSCAN_ENDPOINT = "https://api.etherscan.io/v2/api"


MY_ADDRESS = "0xf25CfADf98Ba5dB0Ce2D04939B665B8232759E8D"
ETHEREUM_FOUNDATION_ADDRRESS = "0xde0B295669a9FD93d5F28D9Ec85E40f4cb697BAe"
VITALIK_ADDRESS = "0xab5801a7d398351b8be11c439e05c5b3259aec9b"

SPECIFIC_TX_HASH = "0xa734a7375f9166c04d8951b5698b38f76f5bb92c336c49cdec8e91a8b849fc7e"


web3 = Web3(Web3.HTTPProvider(SEPOLIA_ENDPOINT))

if not web3.is_connected():
    raise Exception("Could not connect to the Sepolia testnet")
else:
    print("Connected to Sepolia testnet")


def get_last_transactions(address, limit=5):
    params = {
        "apikey": ETHERSCAN_API_KEY,
        "chainid": 11155111,  # Sepolia testnet
        "module": "account",
        "action": "txlist",
        "address": address,
        "page": 1,
        "offset": limit,
        "sort": "desc"
    }

    resp = requests.get(ETHERSCAN_ENDPOINT, params=params, timeout=20)
    data = resp.json()

    if data["status"] != "1":
        return []

    return data["result"]


def main():
    # Q7: check balances of at least 3 Ethereum addresses
    addresses = [
        MY_ADDRESS,
        ETHEREUM_FOUNDATION_ADDRRESS,
        VITALIK_ADDRESS
    ]

    print("\n============ 7: ETH Balances for 3 Addresses ============")
    for addr in addresses:
        try:
            checksum_addr = web3.to_checksum_address(addr)
            wei_balance = web3.eth.get_balance(checksum_addr)
            eth_balance = web3.from_wei(wei_balance, "ether")
            print(f"Address: {checksum_addr}")
            print(f"Balance (Wei)  : {wei_balance}")
            print(f"Balance (Ether): {eth_balance}")
            time.sleep(1)
        except Exception as e:
            print(f"Address: {addr}")
            print(f"Error: {e}")
        print("-" * 50)


    # Q8: retrieve one specific transaction by hash.
    print("\n============ 8: Specific Transaction Details ============")

    try:
        tx = web3.eth.get_transaction(SPECIFIC_TX_HASH)
        time.sleep(1)
        receipt = web3.eth.get_transaction_receipt(SPECIFIC_TX_HASH)

        gas_used = receipt["gasUsed"]
        gas_price = tx["gasPrice"]
        tx_fee_wei = gas_used * gas_price
        status_text = "success" if receipt["status"] == 1 else "failed"

        print(f"Transaction hash           : {SPECIFIC_TX_HASH}")
        print(f"From address               : {tx['from']}")
        print(f"To address                 : {tx['to']}")
        print(f"Value transferred (ETH)    : {web3.from_wei(tx['value'], 'ether')}")
        print(f"Gas price (Wei)            : {gas_price}")
        print(f"Gas used                   : {gas_used}")
        print(f"Transaction fee (Wei)      : {tx_fee_wei}")
        print(f"Block number               : {tx['blockNumber']}")
        print(f"Transaction status         : {status_text}")
        time.sleep(1)
    except Exception as e:
        print(f"Could not fetch transaction details for {SPECIFIC_TX_HASH}: {e}")

    # Q9: calculate statistics from last 5 transactions for the given address.
    print(f"\n============ 9: Statistics for Last 5 Transactions of {MY_ADDRESS} ============")
    try: 
        txs = get_last_transactions(MY_ADDRESS, 5)

        if not txs:
            print("No transactions returned from Etherscan API.")
            return

        sent_wei = 0
        recv_wei = 0
        fees_wei = 0

        for tx in txs:
            frm = tx["from"].lower()
            to = (tx["to"] or "").lower()
            addr = MY_ADDRESS.lower()

            value_wei = int(tx["value"])
            gas_used = int(tx["gasUsed"])
            gas_price = int(tx["gasPrice"])

            if frm == addr:
                sent_wei += value_wei
                fees_wei += gas_used * gas_price

            if to == addr:
                recv_wei += value_wei

        print(f"Transactions analyzed       : {len(txs)}")
        print(f"Total ETH sent              : {web3.from_wei(sent_wei, 'ether')}")
        print(f"Total ETH received          : {web3.from_wei(recv_wei, 'ether')}")
        print(f"Total fees paid (ETH)       : {web3.from_wei(fees_wei, 'ether')}")
    except Exception as e:
        print(f"Error: {e}")
if __name__ == "__main__":
    main()
