import json
import os
from web3 import Web3
from myapp.models import User_table, Slot_table

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Load deployed contract
with open(os.path.join(BASE_DIR, "booking_deployed.json")) as f:
    deploy_data = json.load(f)

w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:7545"))
contract = w3.eth.contract(
    address=deploy_data["address"],
    abi=deploy_data["abi"]
)

def get_all_blockchain_bookings():
    bookings = []

    booking_ids = contract.functions.getAllBookingIds().call()

    for bid in booking_ids:
        (
            bookingId,
            slotId,
            userId,
            stationId,
            fromDate,
            toDate,
            fromTime,
            toTime,
            amount,
            status
        ) = contract.functions.getBooking(bid).call()

        try:
            user = User_table.objects.get(id=userId)
            slot = Slot_table.objects.get(id=slotId)
        except:
            continue

        bookings.append({
            "USER": user,
            "SLOT": slot,
            "date": fromDate,
            "to_date": toDate,
            "status": status
        })

    return bookings
