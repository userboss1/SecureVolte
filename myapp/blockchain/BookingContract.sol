// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract BookingContract {

    struct BookingData {
        uint256 bookingId;
        uint256 slotId;
        uint256 userId;
        uint256 stationId;
        string fromDate;
        string toDate;
        string fromTime;
        string toTime;
        uint256 amount;
        string status;
    }

    uint256 private index_booking = 0;
    mapping(uint256 => BookingData) private bookings;
    uint256[] private bookingIds;

    function addBooking(
        uint256 bookingId,
        uint256 slotId,
        uint256 userId,
        uint256 stationId,
        string memory fromDate,
        string memory toDate,
        string memory fromTime,
        string memory toTime,
        uint256 amount,
        string memory status
    ) public {
        index_booking += 1;
        bookingIds.push(index_booking);
        bookings[index_booking] = BookingData(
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
        );
    }

    function getBooking(uint256 id)
        public
        view
        returns (
            uint256,
            uint256,
            uint256,
            uint256,
            string memory,
            string memory,
            string memory,
            string memory,
            uint256,
            string memory
        )
    {
        BookingData memory b = bookings[id];
        return (
            b.bookingId,
            b.slotId,
            b.userId,
            b.stationId,
            b.fromDate,
            b.toDate,
            b.fromTime,
            b.toTime,
            b.amount,
            b.status
        );
    }

    function getAllBookingIds() public view returns (uint256[] memory) {
        return bookingIds;
    }
}
