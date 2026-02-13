#!/usr/bin/env python3
"""
Question 8: Interacting with a Smart Contract (15 points)
Part A: Reading Contract Data (8 points)
"""
import os
from dotenv import load_dotenv
import json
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
CONTRACT_ADDRESS = "0x1c7D4B196Cb0C7B01d743Fbc6116a902379C7238" # using https://sepolia.etherscan.io/address/0x1c7D4B196Cb0C7B01d743Fbc6116a902379C7238 instead of assign sample contract
ABI = '[{"constant":true,"inputs":[],"name":"name","outputs":[{"name":"","type":"string"}],"type":"function"},{"constant":true,"inputs":[],"name":"symbol","outputs":[{"name":"","type":"string"}],"type":"function"},{"constant":true,"inputs":[],"name":"decimals","outputs":[{"name":"","type":"uint8"}],"type":"function"},{"constant":true,"inputs":[],"name":"totalSupply","outputs":[{"name":"","type":"uint256"}],"type":"function"},{"constant":true,"inputs":[{"name":"_owner","type":"address"}],"name":"balanceOf","outputs":[{"name":"balance","type":"uint256"}],"type":"function"}]'

def main():
    try:
        contract_address = web3.to_checksum_address(CONTRACT_ADDRESS)
        contract_abi = json.loads(ABI)
        # 16: Connects to a deployed ERC-20 token contract 
        print("\n============ 16: Connects to a deployed ERC-20 token contract ============")
        print("Contract address :", contract_address)
        contract_instance = web3.eth.contract(address=contract_address, abi=contract_abi)
        time.sleep(1)

        # 17: token information
        token_name = contract_instance.functions.name().call()
        token_symbol = contract_instance.functions.symbol().call()
        decimals = contract_instance.functions.decimals().call()
        total_supply_raw = contract_instance.functions.totalSupply().call()
        total_supply = total_supply_raw / (10 ** decimals)

        print("\n============ 17: Token Information ============")
        print("Token name       :", token_name)
        print("Token symbol     :", token_symbol)
        print("Decimals         :", decimals)
        print("Total supply     :", total_supply, token_symbol)

        # 18: balances for at least 3 addresses
        addresses = [
            "0x12B36dD2043C723543B44eEBF0900764fb17A29c",
            "0xC5567a5E3370d4DBfB0540025078e283e36A363d",
            "0xd38AB9f1563316DeD5d3B3d5e727d55f410d492E",
        ]

        print("\n============ 18: Token Balances (Human Readable) ============")
        for addr in addresses:
            checksum_addr = web3.to_checksum_address(addr)
            raw_balance = contract_instance.functions.balanceOf(checksum_addr).call()
            human_balance = raw_balance / (10 ** decimals)
            print("Address :", checksum_addr)
            print("Balance :", human_balance, token_symbol)
            print("-" * 50)
    except Exception as e:
        print(f"Error : {e}")

if __name__ == "__main__":
    main()
