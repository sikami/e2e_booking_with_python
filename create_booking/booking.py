from typing import Any, Dict, Optional
from playwright.sync_api import APIRequestContext, APIResponse, expect
import json
from pathlib import Path

# Load booking data from JSON
with open(Path(__file__).parent / "booking_data.json") as f:
    booking_data = json.load(f)

class CreateBooking:
    def __init__(self, api_request_context: APIRequestContext):
        self.api_request_context: APIRequestContext = api_request_context 
        self.booking_id = str

    def _login(self):
        response: APIResponse = self.api_request_context.post("https://restful-booker.herokuapp.com/auth", 
        data=json.dumps({"username": "admin", "password": "password123"}),
        headers={"Content-Type": "application/json"})
        expect(response).to_be_ok()
    
    def _data_validity(self, valid_or_invalid: str):
        data_validity = None
        match valid_or_invalid:
            case "valid":
                data_validity = booking_data["valid_booking"]
            case "invalid missing first name":
                data_validity = booking_data["invalid_missing_firstname_required"]
            case "invalid missing last name":
                data_validity = booking_data["invalid_missing_lastname_required"]
            case "invalid wrong type":
                data_validity = booking_data["invalid_wrong_type"]
            case "invalid bad date format":
                data_validity = booking_data["invalid_bad_date_format"]
            case "invalid date logic":
                data_validity = booking_data["invalid_date_logic"]
            case "invalid negative price":
                data_validity = booking_data["invalid_negative_price"]
            case "invalid missing booking dates":
                data_validity = booking_data["invalid_missing_bookingdates"]
        
        return data_validity
    
    def create_booking(self, valid_or_invalid: str):
        self._login()
        data_to_test = self._data_validity(valid_or_invalid)
        response: APIResponse = self.api_request_context.post("https://restful-booker.herokuapp.com/booking",
        data=json.dumps(data_to_test),
        headers={"Content-Type": "application/json"})

        return response

    def convert_response_to_json(self, response: APIResponse):
        return response.json()
    
    def get_booking_id(self, response: APIResponse):
        response_json = self.convert_response_to_json(response)
        self.booking_id = response_json["bookingid"]
        return self.booking_id

# returning response not json() because response will be used to check status
    def get_booking(self): 
        response: APIResponse = self.api_request_context.get(f"https://restful-booker.herokuapp.com/booking/{self.booking_id}")
        return response
        
