import json
import os
from web3 import Web3
from solcx import compile_source, install_solc

# Install Solidity compiler
install_solc("0.8.0")

# Connect to Ganache
ganache_url = "http://127.0.0.1:7545"
w3 = Web3(Web3.HTTPProvider(ganache_url))

# Set default account safely
try:
    if w3.is_connected():
        w3.eth.default_account = w3.eth.accounts[0]
        print("✅ Connected to Ganache")
    else:
        print("❌ Not connected to Ganache")
        exit()
except Exception as e:
    print("⚠️ Error connecting to Ganache:", e)
    exit()

# Get current folder path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# File paths
sol_path = os.path.join(BASE_DIR, "BookingContract.sol")
deploy_info_path = os.path.join(BASE_DIR, "booking_deployed.json")

# Read Solidity file
with open(sol_path, "r") as file:
    contract_source = file.read()

# Compile contract
compiled_sol = compile_source(contract_source, solc_version="0.8.0")
contract_interface = compiled_sol['<stdin>:BookingContract']

# 🚀 ALWAYS DEPLOY NEW CONTRACT
BookingContract = w3.eth.contract(
    abi=contract_interface["abi"],
    bytecode=contract_interface["bin"]
)

print("🚀 Deploying contract...")

tx_hash = BookingContract.constructor().transact()
tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)

# Save contract details
with open(deploy_info_path, "w") as f:
    json.dump({
        "address": tx_receipt.contractAddress,
        "abi": contract_interface["abi"]
    }, f)

print("✅ Contract deployed at:", tx_receipt.contractAddress)