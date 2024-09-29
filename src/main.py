"""This is the main entrypoint of the application."""

from src.data.models import ClientRecord, AirlineRecord, FlightRecord
from src.record.record_manager import RecordManager
from src.record.record_validator import validate_record
from src.record.storage_manager import save_records, load_records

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

    # airline = AirlineRecord(id=1, company_name="Airline 1")
    # record_manager.create_record(airline)

    # flight = FlightRecord(
    #     client_id=1,
    #     airline_id=1,
    #     date=datetime(2023, 7, 1, 10, 0),
    #     start_city="London",
    #     end_city="Paris",
    # )
    # record_manager.create_record(flight)

    retrieved_client = record_manager.search_record(1, "Client")
    print(retrieved_client)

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

    print(load_records())

    record_manager.delete_record(1, "Client")

    print(load_records())


if __name__ == "__main__":
    main()

