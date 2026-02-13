#!/usr/bin/env python3
"""
Question 8: Interacting with a Smart Contract (15 points)
Part B: Understanding Contract Events (7 points)
"""
import os
from dotenv import load_dotenv
from collections import defaultdict
import time

from web3 import Web3

load_dotenv()  # loading env variable

INFURA_API_KEY = os.getenv("INFURA_API_KEY")
SEPOLIA_ENDPOINT = f"https://sepolia.infura.io/v3/{INFURA_API_KEY}"

web3 = Web3(Web3.HTTPProvider(SEPOLIA_ENDPOINT))

if not web3.is_connected():
    raise Exception("Could not connect to the Sepolia testnet")
else:
    print("Connected to Sepolia testnet")

# CONTRACT_ADDRESS = "0x7af963cF6D228E564e2A0aA0DdBF06210B38615D"
CONTRACT_ADDRESS = "0x1c7D4B196Cb0C7B01d743Fbc6116a902379C7238" # using https://sepolia.etherscan.io/address/0xf08A50178dfcDe18524640EA6618a1f965821715 instead of assign sample contract
ABI = '[{"constant":true,"inputs":[],"name":"name","outputs":[{"name":"","type":"string"}],"type":"function"},{"constant":true,"inputs":[],"name":"symbol","outputs":[{"name":"","type":"string"}],"type":"function"},{"constant":true,"inputs":[],"name":"decimals","outputs":[{"name":"","type":"uint8"}],"type":"function"},{"constant":true,"inputs":[],"name":"totalSupply","outputs":[{"name":"","type":"uint256"}],"type":"function"},{"constant":true,"inputs":[{"name":"_owner","type":"address"}],"name":"balanceOf","outputs":[{"name":"balance","type":"uint256"}],"type":"function"},{"anonymous":false,"inputs":[{"indexed":true,"name":"from","type":"address"},{"indexed":true,"name":"to","type":"address"},{"indexed":false,"name":"value","type":"uint256"}],"name":"Transfer","type":"event"}]'

def main():
    try:
        contract_address = web3.to_checksum_address(CONTRACT_ADDRESS)
        contract_instance = web3.eth.contract(address=contract_address, abi=ABI)

        # 19: retrieve Transfer events for a specific block range (default: last 100 blocks)

        # latest_block = web3.eth.block_number
        # block_window = int(os.getenv("EVENT_BLOCK_WINDOW", "5"))
        # from_block = max(0, latest_block - block_window + 1)
        # to_block = latest_block

        #  fixing block range 10248569 to 10248573
        from_block = 10248569
        to_block = 10248573

        decimals = contract_instance.functions.decimals().call()
        time.sleep(1)
        symbol = contract_instance.functions.symbol().call()
        time.sleep(1)

        print("\n============ 19: Retrieve Transfer Events ============")
        print("Contract address :", contract_address)
        print("Block range      :", from_block, "to", to_block)
        print("Token symbol     :", symbol)
        print("Token decimals   :", decimals)

        transfer_events = contract_instance.events.Transfer().get_logs(
            from_block=from_block,
            to_block=to_block,
        )
        time.sleep(1)

        total_transfers = len(transfer_events)
        print("Total transfers  :", total_transfers)

        if total_transfers == 0:
            print("No Transfer events found in this block range.")
            return

        sent_totals = defaultdict(int)
        recv_totals = defaultdict(int)
        largest_event = None

        print("\nTransfer events:")
        for event in transfer_events:
            from_addr = event["args"]["from"]
            to_addr = event["args"]["to"]
            value_raw = int(event["args"]["value"])
            value_human = value_raw / (10 ** decimals)

            sent_totals[from_addr] += value_raw
            recv_totals[to_addr] += value_raw

            if largest_event is None or value_raw > largest_event["value_raw"]:
                largest_event = {
                    "from": from_addr,
                    "to": to_addr,
                    "value_raw": value_raw,
                    "tx_hash": event["transactionHash"].hex(),
                }

            print("From   :", from_addr)
            print("To     :", to_addr)
            print("Amount :", value_human, symbol)
            print("-" * 50)

        # 20: event analysis
        top_sender, top_sender_raw = max(sent_totals.items(), key=lambda item: item[1])
        top_receiver, top_receiver_raw = max(recv_totals.items(), key=lambda item: item[1])
        largest_human = largest_event["value_raw"] / (10 ** decimals)

        print("\n============ 20: Event Analysis ============")
        print("Address sent most tokens     :", top_sender)
        print("Address received most tokens :", top_receiver)
        print("Largest single transfer      :", largest_human, symbol)
    except Exception as e:
        print(f"Error : {e}")

if __name__ == "__main__":
    main()
