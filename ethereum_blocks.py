#!/usr/bin/env python3
"""
Question 6: Interacting with Ethereum Using Web3.py (20 points)
Part A: Connecting to Ethereum and Reading Block Data (8 points )
"""

import os
from datetime import datetime, timezone
import time
from dotenv import load_dotenv

load_dotenv() # loading env variable

from web3 import Web3


INFURA_API_KEY = os.getenv("INFURA_API_KEY")
SEPOLIA_ENDPOINT = f"https://sepolia.infura.io/v3/{INFURA_API_KEY}"

SPECIFIC_BLOCK_NUMBER = 10243170 


web3 = Web3(Web3.HTTPProvider(SEPOLIA_ENDPOINT))
if not web3.is_connected():
    raise("Could not connect to the Sepolia testnet")
else:
    print("============ 3: Conntected to Sepolia testnet ============")

def print_block_info(label, block):
    print(f"\n============ {label} ============")
    print(f"Block number                : {block['number']}")
    print(f"Block hash                  : {block['hash'].hex()}")
    print(f"Timestamp                   : {block['timestamp']} ({format_utc_timestamp(block['timestamp'])})")
    print(f"Number of transactions      : {len(block['transactions'])}")
    print(f"Miner address               : {block['miner']}")
    print(f"Gas used                    : {block['gasUsed']}")
    print(f"Gas limit                   : {block['gasLimit']}")

    
def format_utc_timestamp(ts):
    dt = datetime.fromtimestamp(ts, tz=timezone.utc)
    return dt.strftime("%Y-%m-%d %H:%M:%S UTC")


def calc_avg_gas_per_tx(block):
    no_of_transactions = len(block["transactions"])
    if no_of_transactions == 0:
        return 0.0
    return block["gasUsed"] / no_of_transactions

def main():
    try:
        latest_block = web3.eth.get_block("latest")
        print_block_info("4: Latest Block Info", latest_block)

        time.sleep(1) # Wait 1 second between requests

        specific_block = web3.eth.get_block(SPECIFIC_BLOCK_NUMBER)
        print_block_info(f"5: Specific Block Info", specific_block)

        time_diff_seconds = abs(latest_block["timestamp"] - specific_block["timestamp"])
        latest_avg_gas = calc_avg_gas_per_tx(latest_block)
        specific_avg_gas = calc_avg_gas_per_tx(specific_block)

        print("\n============6: Block Comparison ============")
        print(f"Time difference between two blocks  (in seconds)    : {time_diff_seconds}")
        print(f"Average gas used per transaction in latest block    : {latest_avg_gas:.2f}")
        print(f"Average gas used per transaction in specific block  : {specific_avg_gas:.2f}")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
