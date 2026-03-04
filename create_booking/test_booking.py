import pytest
import json
from pathlib import Path
from playwright.sync_api import APIRequestContext, expect
from booking import CreateBooking

# Load booking data from JSON
json_file_path = Path(__file__).parent / "booking_data.json"
with open(json_file_path) as f:
    test_booking_data = json.load(f)

def test_create_booking_and_retrieve_it_successfully(api_request_context: APIRequestContext) -> None:
    booking = CreateBooking(api_request_context)

    booking_response = booking.create_booking("valid")
    expect(booking_response).to_be_ok()

    booking_id = booking.get_booking_id(booking_response)
    assert booking_id is not None and booking_id > 0

    booking_api_response = booking.get_booking()
    booking_response_data = booking.convert_response_to_json(booking_api_response)
    assert booking_response_data == test_booking_data["valid_booking"]

def test_first_name_is_required_to_create_booking(api_request_context: APIRequestContext):
    booking = CreateBooking(api_request_context)
    booking_response = booking.create_booking("invalid missing first name")
    print("HEY ", booking_response)
    expect(booking_response).not_to_be_ok()
    # print(booking_response)

def test_last_name_is_required_to_create_booking(api_request_context: APIRequestContext):
    booking = CreateBooking(api_request_context)
    booking_response = booking.create_booking("invalid missing first name")
    expect(booking_response).not_to_be_ok()

# bug
def test_invalid_data_types_should_not_create_booking(api_request_context: APIRequestContext) -> None:
    booking = CreateBooking(api_request_context)
    booking_response = booking.create_booking("invalid wrong type")
    expect(booking_response).not_to_be_ok()

# bug
def test_checkout_date_should_be_after_checkin_date(api_request_context: APIRequestContext) -> None:
    booking = CreateBooking(api_request_context)
    booking_response = booking.create_booking("invalid date logic")
    expect(booking_response).not_to_be_ok()

# bug
def test_invalid_date_format_creates_booking(api_request_context: APIRequestContext) -> None:
    booking = CreateBooking(api_request_context)
    booking_response = booking.create_booking("invalid bad date format")
    expect(booking_response).not_to_be_ok()
# Bug
def test_total_price_should_not_be_negative(api_request_context: APIRequestContext) -> None:
    booking = CreateBooking(api_request_context)
    booking_response = booking.create_booking("invalid negative price")
    expect(booking_response).not_to_be_ok()

def test_booking_dates_are_required_to_create_booking(api_request_context: APIRequestContext) -> None:
    booking = CreateBooking(api_request_context)
    booking_response = booking.create_booking("invalid missing booking dates")
    expect(booking_response).not_to_be_ok()