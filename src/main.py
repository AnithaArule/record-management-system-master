"""This is the main entrypoint of the application."""
from datetime import datetime

from src.data.models import ClientRecord, AirlineRecord, FlightRecord
from src.record.record_manager import RecordManager
from src.record.storage_manager import load_records

def main():
    record_manager = RecordManager()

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
    record_manager.create_record(client)

    duplicate_client = ClientRecord(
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
    record_manager.create_record(duplicate_client)

    airline = AirlineRecord(id=111, company_name="Airline 111")
    record_manager.create_record(airline)

    duplicate_airline = AirlineRecord(id=111, company_name="Airline 111")
    record_manager.create_record(duplicate_airline)

    flight = FlightRecord(
        client_id=3,
        airline_id=3,
        date= datetime(2023, 7, 1, 10, 0),
        start_city="London",
        end_city="Paris",
    )

    duplicate_flight = FlightRecord(
        client_id=3,
        airline_id=3,
        date= datetime(2023, 7, 1, 10, 0),
        start_city="London",
        end_city="Paris",
    )
    record_manager.create_record(duplicate_flight)

    print("Initial Created Records (Should contain no duplicates):")
    print(load_records())

    retrieved_client = record_manager.search_record(1, "Client")
    print("Retrieved client: by search ")
    print(retrieved_client)

    retrieved_airline = record_manager.search_record(111, "Airline")
    print("Retrieved airline:")
    print(retrieved_airline)

    retrieved_flight = record_manager.search_record((3,3), "Flight")
    print("Retrieved flight:")
    print(retrieved_flight)

    updated_client = ClientRecord(
        id=1,
        name="John Smith 2",
        address_line_1="321 Road",
        address_line_2="Another Place",
        address_line_3="Another Town",
        city="Another City",
        state="NY",
        zip_code="202",
        country="USA",
        phone_number="202202"
    )
    record_manager.update_record(updated_client)

    updated_airline = AirlineRecord(id=111, company_name="Airline 222")
    record_manager.update_record(updated_airline)

    updated_client = FlightRecord(
        client_id=3,
        airline_id=3,
        date= datetime(2023, 12, 12, 12, 0),
        start_city="Madrid",
        end_city="Tokyo",
    )
    record_manager.update_record(updated_client)

    print("Updated Records:")
    print(load_records())

    record_manager.delete_record(1, "Client")
    record_manager.delete_record(111, "Airline")
    record_manager.delete_record((3,3), "Flight")

    print("Deleted Records:")
    print(load_records())


if __name__ == "__main__":
    main()

