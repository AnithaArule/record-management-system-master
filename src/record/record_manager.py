"""This fill will manage the interactions with the records.
Including Adding, deleting, modifying and searching records."""

from typing import Union
from src.data.models import ClientRecord, AirlineRecord, FlightRecord
from src.record.storage_manager import load_records, save_records
from src.record.record_validator import validate_record

class RecordManager:
    def __init__(self):
        self.records = load_records()

    def create_record(self, record: Union[ClientRecord, AirlineRecord, FlightRecord]) -> None:
        """Create a new record. Takes in any of the current record types."""
        if validate_record(record):
            self.records.append(record.to_dict())
            save_records(self.records)

    def delete_record(self, record_id: int, record_type: str) -> None:
        """Delete a record by ID and type."""
        self.records = [r for r in self.records if not (r['id'] == record_id and r['type'] == record_type)]
        save_records(self.records)

    def update_record(self, record: Union[ClientRecord, AirlineRecord, FlightRecord]) -> None:
        """Update an existing record. Takes in any of the current record types."""
        if validate_record(record):
            for i, r in enumerate(self.records):
                if r['id'] == record.id and r['type'] == record.type:
                    self.records[i] = record.to_dict()
                    break
            save_records(self.records)

    def search_record(self, record_id: int, record_type: str) -> Union[ClientRecord, AirlineRecord, FlightRecord, None]:
        """Get a record by ID and type. Takes in any of the current record types. Returns None if record does not exist."""
        for r in self.records:
            if r['id'] == record_id and r['type'] == record_type:
                if record_type == "Client":
                    return ClientRecord(**r)
                elif record_type == "Airline":
                    return AirlineRecord(**r)
                elif record_type == "Flight":
                    return FlightRecord(**r)
        return None
