"""This file contains the models used for the records."""

from dataclasses import dataclass, asdict
from datetime import datetime

@dataclass
class ClientRecord:
    """Client record data class."""
    id: int
    name: str
    address_line_1: str
    address_line_2: str
    address_line_3: str
    city: str
    state: str
    zip_code: str
    country: str
    phone_number: str
    type: str = "Client"

    def to_dict(self):
        return asdict(self)

@dataclass
class AirlineRecord:
    """Airline record data class."""
    id: int
    company_name: str
    type: str = "Airline"

    def to_dict(self):
        return asdict(self)

@dataclass
class FlightRecord:
    """Flight record data class."""
    client_id: int
    airline_id: int
    date: datetime
    start_city: str
    end_city: str
    type: str = "Flight"

    def to_dict(self):
        return {**asdict(self), 'date': self.date.isoformat()}
