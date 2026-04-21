import json
import os
from web3 import Web3

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(BASE_DIR, "booking_deployed.json")) as f:
    deploy_data = json.load(f)

try:
    w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:7545"))
    if w3.is_connected():
        w3.eth.default_account = w3.eth.accounts[0]
        contract = w3.eth.contract(
            address=deploy_data["address"],
            abi=deploy_data["abi"]
        )
    else:
        print("Warning: Ganache is not connected. Blockchain features will be disabled.")
        w3 = None
        contract = None
except Exception as e:
    print(f"Blockchain connection error: {e}")
    w3 = None
    contract = None

