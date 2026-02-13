#!/usr/bin/env python3
"""
Question 7: Creating and Managing Ethereum Accounts (15 points)
Part B: Transaction Construction (7 points)
"""
import os
from dotenv import load_dotenv
from web3 import Web3
from eth_account import Account

load_dotenv()  # loading env variable

INFURA_API_KEY = os.getenv("INFURA_API_KEY")
SEPOLIA_ENDPOINT = f"https://sepolia.infura.io/v3/{INFURA_API_KEY}"
SEPOLIA_CHAIN_ID = 11155111

web3 = Web3(Web3.HTTPProvider(SEPOLIA_ENDPOINT))

if not web3.is_connected():
    raise Exception("Could not connect to the Sepolia testnet")
else:
    print("Connected to Sepolia testnet")


def construct_raw_transaction(sender_address, receiver_address):
    print("\n============ 13: Construct a raw Ethereum transaction ============")
    chain_id = web3.eth.chain_id
    nonce = web3.eth.get_transaction_count(sender_address)
    gas_price = web3.eth.gas_price
    value_wei = web3.to_wei(0.001, "ether")

    tx = {
        "nonce": nonce,
        "to": receiver_address,
        "value": value_wei,
        "gas": 21000,
        "gasPrice": gas_price,
        "chainId": chain_id
    }

    print("From address                :", sender_address)
    print("To address                  :", receiver_address)
    print("Value (ETH)                 :", web3.from_wei(value_wei, "ether"))
    print("Gas limit                   :", tx["gas"])
    print("Gas price (Wei)             :", tx["gasPrice"])
    print("Nonce (from network)        :", tx["nonce"])
    print("Chain ID                    :", tx["chainId"])
    if chain_id != SEPOLIA_CHAIN_ID:
        print("Warning: expected Sepolia chain ID 11155111.")

    return tx


def explain_signed_transaction(signed_tx):
    raw_tx = getattr(signed_tx, "raw_transaction", None)
    if raw_tx is None:
        raw_tx = signed_tx.rawTransaction

    tx_hash_hex = web3.to_hex(signed_tx.hash)


    print("\n============ 15: Signed transaction in hex and explanation ============")
    print("Signed raw transaction hex  :", web3.to_hex(raw_tx))
    print("Signed transaction hash     :", tx_hash_hex)

    print("\nSignature components (decimal and hex):")
    print(f"- v         : {signed_tx.v} ({hex(signed_tx.v)})")
    print(f"- r         : {signed_tx.r} ({hex(signed_tx.r)})")
    print(f"- s         : {signed_tx.s} ({hex(signed_tx.s)})")

    print("\nSignature consists of {v, r, s}:")
    print("- v: Recovery identifier  ref: Appedix F in https://ethereum.github.io/yellowpaper/paper.pdf")
    print("- r: First number in the ECDSA signature.")
    print("- s: Second number in the ECDSA signature.")
    print("- Together, v/r/s prove the tx was signed by the private key owner.")


def main():
    # Use a newly created account for the "from" address (assignment requirement).
    sender_account = web3.eth.account.create()
    sender_address = sender_account.address
    sender_private_key = sender_account.key

    receiver_address = "0xf25CfADf98Ba5dB0Ce2D04939B665B8232759E8D"

    print("\nCreated sender account for this demo:")
    print("Sender address              :", sender_address)
    print("Sender private key (hex)    :", web3.to_hex(sender_private_key))

    tx = construct_raw_transaction(sender_address, receiver_address)

    print("\n============ 14: Sign the transaction ============")
    signed_tx = Account.sign_transaction(tx, sender_private_key)
    print(signed_tx)

    explain_signed_transaction(signed_tx)

if __name__ == "__main__":
    main()
