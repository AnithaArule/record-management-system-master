"""This is the main entrypoint of the application."""

from src.data.models import ClientRecord, AirlineRecord, FlightRecord
from src.record.record_validator import validate_record
from src.record.storage_manager import save_records, load_records
import datetime

def main():
    client = ClientRecord(
        id=1,
        name="John Smith",
        address_line_1="123 Road",
        address_line_2="Some Place",
        address_line_3="Some Town",
        city="City",
        state="DC",
        zip_code="101",
        country="USA",
        phone_number="101101"
    )
    airline = AirlineRecord(id=1, company_name="Airline 1")
    flight = FlightRecord(
        client_id=1,
        airline_id=1,
        date=datetime.datetime(2023, 7, 1, 10, 0),
        start_city="London",
        end_city="Paris",
    )

    test_record_list = []
    test_record_list.append(client)
    test_record_list.append(airline)
    test_record_list.append(flight)
    save_records(test_record_list)
    loaded_records = load_records()
    print(loaded_records)


if __name__ == "__main__":
    main()

