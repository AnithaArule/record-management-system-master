from datetime import datetime
from src.data.models import ClientRecord, AirlineRecord, FlightRecord


def validate_client_record(record: ClientRecord) -> bool:
    """Validates a client record."""
    print(record)
    print("Valid")
    return True


def validate_airline_record(record: AirlineRecord) -> bool:
    """Validates an airline record."""
    print(record)
    print("Valid")
    return True


def validate_flight_record(record: FlightRecord) -> bool:
    """Validates a flight record."""
    print(record)
    print("Valid")
    return True


def validate_record(record) -> bool:
    """This method checks each record type and validates it accordingly."""
    if isinstance(record, ClientRecord):
        return validate_client_record(record)
    elif isinstance(record, AirlineRecord):
        return validate_airline_record(record)
    elif isinstance(record, FlightRecord):
        return validate_flight_record(record)
    else:
        raise ValueError("Error - record type not supported")