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
        """Create a new record, only if record is valid and identifiers for its type are not already taken. Takes in any of the current record types."""
        if validate_record(record) and not self.record_already_exists(record):
            self.records.append(record.to_dict())
            save_records(self.records)

    def delete_record(self, record_identifier: Union[int, tuple], record_type: str) -> None:
        """Delete a record by ID and type. Iterates through the list and sets itself to those which do not match on identifier and type."""
        if isinstance(record_identifier, int):
            self.records = [r for r in self.records if not (r.get('id') == record_identifier and r['type'] == record_type)]
        elif isinstance(record_identifier, tuple):
            client_id, airline_id, = record_identifier
            self.records = [r for r in self.records if not (r.get('client_id') == client_id and r.get('airline_id') == airline_id)]
        save_records(self.records)

    def update_record(self, record: Union[ClientRecord, AirlineRecord, FlightRecord]) -> None:
        """Update an existing record. Takes in any of the current record types."""
        if validate_record(record):
            for i, r in enumerate(self.records):
                if isinstance(record, FlightRecord):
                    if r.get('client_id') == record.client_id and r.get('airline_id') == record.airline_id:
                        self.records[i] = record.to_dict()
                        break
                elif r.get('id') == record.id and r['type'] == record.type:
                    self.records[i] = record.to_dict()
                    break
            save_records(self.records)

    def search_record(self, record_identifier: Union[int, tuple], record_type: str) -> Union[ClientRecord, AirlineRecord, FlightRecord, None]:
        """Get a record by record_identifier and type. Takes in any of the current record types. Returns None if record does not exist."""
        for r in self.records:
            if isinstance(record_identifier, int):
                """TODO: Fix this. Sometimes a flight record is checked here and it caises a crash. 
                There is probably a similar crash for each of these r['id'] checks."""
                if r['id'] == record_identifier and r['type'] == record_type:
                    if record_type == "Client":
                        return ClientRecord(**r)
                    elif record_type == "Airline":
                        return AirlineRecord(**r)
            elif isinstance(record_identifier, tuple):
                client_id, airline_id = record_identifier
                if record_type == "Flight" and r.get('client_id') == client_id and r.get('airline_id') == airline_id:
                    return FlightRecord(**r)
        return None

    def record_already_exists(self, record: Union[ClientRecord, AirlineRecord, FlightRecord]) -> bool:
        """Check if record of same 'type' and identifiers already exists"""
        for i, r in enumerate(self.records):
            if isinstance(record, FlightRecord):
                if r.get('client_id') == record.client_id and r.get('airline_id') == record.airline_id:
                    return True
            elif r.get('id') == record.id and r['type'] == record.type:
                return True
        return False
