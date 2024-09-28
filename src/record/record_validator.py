"""This file validates each type of record"""

from src.data.models import ClientRecord, AirlineRecord, FlightRecord


def validate_client_record(record: ClientRecord) -> bool:
    """Validates a client record."""
    if record.id < 0:
        print("Client ID cannot be negative")
    if not record.name or record.name == "":
        print("Client name cannot be empty")
        return False
    if not record.address_line_1 or record.address_line_1 == "":
        print("Address Line 1 cannot be empty")
        return False
    if not record.city or record.city == "":
        print("City cannot be empty")
        return False
    if not record.state or record.state == "":
        print("State cannot be empty")
        return False
    if not record.zip_code or record.zip_code == "":
        print("Zip Code cannot be empty")
        return False
    if not record.country or record.country == "":
        print("Country cannot be empty")
        return False
    if not record.phone_number or record.phone_number == "":
        print("Phone Number cannot be empty")
        return False
    if not record.type or record.type == "" or record.type != "Client":
        print("Type cannot be empty")
        return False
    print("valid")
    return True


def validate_airline_record(record: AirlineRecord) -> bool:
    """Validates an airline record."""
    if record.id < 0:
        print("Airline ID cannot be negative")
        return False
    if not record.company_name or record.company_name == "":
        print("Company name cannot be empty")
        return False
    if not record.type or record.type == "" or record.type != "Airline":
        print("Type cannot be empty")
        return False
    print("valid")
    return True


def validate_flight_record(record: FlightRecord) -> bool:
    """Validates a flight record."""
    if record.client_id < 0:
        print("Invalid client ID")
        return False
    if record.airline_id < 0:
        print("Invalid airline ID")
        return False
    if not record.date:
        print("Flight date cannot be empty")
        return False
    # do we support past and/or future dates?
    #if record.date < datetime.now():
    #    print("Flight date cannot be in the past")
    #    return False
    #if record.date > datetime.now():
    #    print("Flight date cannot be in the future")
    #    return False
    if not record.start_city or record.start_city == "":
        print("Start city cannot be empty")
        return False
    if not record.end_city or record.end_city == "":
        print("End city cannot be empty")
        return False
    print("valid")
    return True


def validate_record(record) -> bool:
    """This method checks for each record type and validates it accordingly."""
    if isinstance(record, ClientRecord):
        return validate_client_record(record)
    elif isinstance(record, AirlineRecord):
        return validate_airline_record(record)
    elif isinstance(record, FlightRecord):
        return validate_flight_record(record)
    else:
        raise ValueError("Error - record type not supported")