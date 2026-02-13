#!/usr/bin/env python3
"""
Question 7: Creating and Managing Ethereum Accounts (15 points)
Part A: Account Creation and Key Management (8 points)
"""
import os
from dotenv import load_dotenv
import json
from web3 import Web3
from eth_account import Account
from eth_account.messages import encode_defunct
from eth_keys import keys
from mnemonic import Mnemonic
from web3.middleware import SignAndSendRawMiddlewareBuilder


load_dotenv()  # loading env variable

INFURA_API_KEY = os.getenv("INFURA_API_KEY")
SEPOLIA_ENDPOINT = f"https://sepolia.infura.io/v3/{INFURA_API_KEY}"

web3 = Web3(Web3.HTTPProvider(SEPOLIA_ENDPOINT))

if not web3.is_connected():
    raise Exception("Could not connect to the Sepolia testnet")
else:
    print("Connected to Sepolia testnet")


def derive_address_from_public_key(public_key_hex):
    public_key_no_prefix = public_key_hex[2:] if public_key_hex.startswith("0x") else public_key_hex
    public_key_bytes = bytes.fromhex(public_key_no_prefix)
    public_key_hash = web3.keccak(public_key_bytes)
    derived_address = web3.to_checksum_address("0x" + public_key_hash[-20:].hex())
    return public_key_hash.hex(), derived_address


def create_eth_account():
    print("\n============ 10: New Ethereum Account ============")
    account = web3.eth.account.create()
    private_key_hex = web3.to_hex(account.key)
 
    print("Private key (hex)            :", private_key_hex)
    print("Address                      :", account.address)

    print("\nRelationship between private key and address:")
    print("1. Derive public key from private key using elliptic-curve cryptography (secp256k1)")
    print("2. Derive address from public key using the Keccak-256 algorithm.")

    public_key_hex = keys.PrivateKey(account.key).public_key.to_hex()
    public_key_hash_hex, derived_address = derive_address_from_public_key(public_key_hex)

    print("Public key (hex)             :", public_key_hex)
    print("Keccak-256(public key)       :", f"0x{public_key_hash_hex}")
    print("Address derived from hash    :", derived_address)
    return account
  
def create_eth_account_from_mnemoic():
    print("\n============ 11: Implements key derivation ============")
    mnemo = Mnemonic("english")
    words = mnemo.generate()
  

    # The use of the Mnemonic features of Account is disabled by default until its API stabilizes. To use these features, please enable them by running `Account.enable_unaudited_hdwallet_features()` and try again.
    web3.eth.account.enable_unaudited_hdwallet_features()
    #Generated Acct from Mnemonic
    account = Account.from_mnemonic(words)
    account_private_key = web3.to_hex(account.key)

    print("mnemoic words        =", words)
    print("dervied private key  =",account_private_key)
    print("account address      =" ,account.address)

    dummy_password = "my_password"
    keystore = account.encrypt(dummy_password)

    print("keystore JSON")
    print(json.dumps(keystore, indent=2))
    # Save the encrypted dictionary to a JSON file
    keystore_filename = f"keystore-{account.address}.json"
    with open(keystore_filename, "w") as f:
        json.dump(keystore, f)
    private_key = web3.eth.account.decrypt(keystore, dummy_password)
    print("decrypted private key from JSON file =", web3.to_hex(private_key))
    return words, account

def verify_account_ownership(signer_account, different_account):
    print("\n============ 12: Verifies account ownership ============")

    message_text = "ENSE 885BH - Verifies account ownership "
    message = encode_defunct(text=message_text)

    signed_message = Account.sign_message(message, signer_account.key)
    recovered_address = Account.recover_message(message, signature=signed_message.signature)

    verified_by_signer = recovered_address.lower() == signer_account.address.lower()
    verified_by_different = recovered_address.lower() == different_account.address.lower()

    print("Message                          :", message_text)
    print("Signer address                   :", signer_account.address)
    print("Signature                        :", signed_message.signature.hex())
    print("Recovered address                :", recovered_address)
    print("Verified with signer             :", verified_by_signer)
    print("Different address                :", different_account.address)
    print("Verified with a different address:", verified_by_different)

def main():
    account_1 = create_eth_account()
    words, account_2 = create_eth_account_from_mnemoic()
    verify_account_ownership(account_1, account_2)


if __name__ == "__main__":
    main()
