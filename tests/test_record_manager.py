import unittest
from datetime import datetime
from unittest.mock import patch

from src.data.models import ClientRecord, AirlineRecord, FlightRecord
from src.record.record_manager import RecordManager


class TestRecordManager(unittest.TestCase):

    def setUp(self):
        print("Setup called ")
        # Patch - mock service that load_records and save_records functions to avoid file system operations
        patcher1 = patch('src.record.storage_manager.load_records', return_value=[])
        patcher2 = patch('src.record.storage_manager.save_records')
        self.mock_load_records = patcher1.start()
        self.mock_save_records = patcher2.start()

        # Mock the record validator
        self.mock_validate_record = patch('src.record.record_validator.validate_record', return_value=True).start()

        # Initialize RecordManager with empty records
        self.record_manager = RecordManager()

    def tearDown(self):
        patch.stopall()

    def test_create_record_client(self):
        client_record = ClientRecord(id=1, type='Client', name='John Doe', address_line_1='123 Main St',
                                     address_line_2='',
                                     address_line_3='', city='New York', state='NY', zip_code='10001', country='USA',
                                     phone_number='555-1234')

        self.record_manager.create_record(client_record)
        self.assertEqual(len(self.record_manager.records), 1)
        self.assertEqual(self.record_manager.records[0]['id'], 1)
        self.assertEqual(self.record_manager.records[0]['name'], 'John Doe')
        print("Client record created:::::: ", self.record_manager.records[0])

    def test_update_record_client(self):
        client_record = ClientRecord(id=1, type='Client', name='John Doe', address_line_1='123 Main St',
                                     address_line_2='',
                                     address_line_3='', city='New York', state='NY', zip_code='10001', country='USA',
                                     phone_number='555-1234')
        print("Client record::::::::: ", self.record_manager.records[0])
        updated_client = ClientRecord(id=1, type='Client', name='Smith Dowe', address_line_1='123 Main St',
                                      address_line_2='',
                                      address_line_3='', city='New York', state='NY', zip_code='10001', country='USA',
                                      phone_number='555-4321')

        self.record_manager.records = [client_record.to_dict()]
        self.record_manager.update_record(updated_client)

        self.assertEqual(len(self.record_manager.records), 1)
        self.assertEqual(self.record_manager.records[0]['name'], 'Smith Dowe')
        self.assertEqual(self.record_manager.records[0]['phone_number'], '555-4321')
        print("Updated Client record:::::::: ", self.record_manager.records[0])

    def test_search_record_client(self):
        client_record = ClientRecord(id=1, type='Client', name='John Doe', address_line_1='123 Main St',
                                     address_line_2='',
                                     address_line_3='', city='New York', state='NY', zip_code='10001', country='USA',
                                     phone_number='555-1234')

        self.record_manager.records = [client_record.to_dict()]
        result = self.record_manager.search_record(1, 'Client')

        self.assertIsNotNone(result)
        self.assertEqual(result.name, 'John Doe')
        print("result:::::: ", result)

    def test_record_already_exists(self):
        client_record = ClientRecord(id=1, type='Client', name='John Doe', address_line_1='123 Main St',
                                     address_line_2='',
                                     address_line_3='', city='New York', state='NY', zip_code='10001', country='USA',
                                     phone_number='555-1234')
        print("client record :::::: ", client_record)
        self.record_manager.records = [client_record.to_dict()]
        self.assertTrue(self.record_manager.record_already_exists(client_record))

        new_client = ClientRecord(id=2, type='Client', name='Jane Doe', address_line_1='124 Main St', address_line_2='',
                                  address_line_3='', city='New York', state='NY', zip_code='10002', country='USA',
                                  phone_number='555-5678')

        self.assertFalse(self.record_manager.record_already_exists(new_client))

    def test_delete_record_client(self):
        client_record = ClientRecord(id=1, type='Client', name='John Doe', address_line_1='123 Main St',
                                     address_line_2='',
                                     address_line_3='', city='New York', state='NY', zip_code='10001', country='USA',
                                     phone_number='555-1234')

        self.record_manager.records = [client_record.to_dict()]
        self.record_manager.delete_record(1, 'Client')
        self.assertEqual(len(self.record_manager.records), 0)

    def test_create_record_flight(self):
        flight_date = datetime(2023, 10, 1, 14, 30)
        flight_record = FlightRecord(client_id=1, airline_id=1, date=flight_date,
                                     start_city='New York',
                                     end_city='Los Angeles')

        self.record_manager.create_record(flight_record)
        self.assertEqual(len(self.record_manager.records), 1)
        self.assertEqual(self.record_manager.records[0]['client_id'], 1)
        self.assertEqual(self.record_manager.records[0]['start_city'], 'New York')

    def test_update_record_flight(self):
        flight_date = datetime(2023, 10, 1, 14, 30)
        flight_record = FlightRecord(client_id=1, airline_id=1, date=flight_date,
                                     start_city='New York',
                                     end_city='Los Angeles')

        update_record = FlightRecord(client_id=1, airline_id=1, date=flight_date,
                                     start_city='California',
                                     end_city='Los Angeles')

        self.record_manager.records = [flight_record.to_dict()]
        self.record_manager.update_record(update_record)
        self.assertEqual(len(self.record_manager.records), 1)
        self.assertEqual(self.record_manager.records[0]['client_id'], 1)
        self.assertEqual(self.record_manager.records[0]['start_city'], 'California')

    def test_search_record_flight(self):
        flight_date = datetime(2023, 10, 1, 14, 30)
        flight_record = FlightRecord(client_id=1, airline_id=1, date=flight_date,
                                     start_city='New York',
                                     end_city='Los Angeles')

        self.record_manager.records = [flight_record.to_dict()]
        result = self.record_manager.search_record((1, 1), 'Flight')

        self.assertIsNotNone(result)
        self.assertEqual(result.start_city, 'New York')

    def test_delete_record_flight(self):
        flight_date = datetime(2023, 10, 1, 14, 30)
        flight_record = FlightRecord(client_id=1, airline_id=1, date=flight_date,
                                     start_city='New York',
                                     end_city='Los Angeles')

        self.record_manager.records = [flight_record.to_dict()]
        self.record_manager.delete_record((1, 1), 'Flight')
        self.assertEqual(len(self.record_manager.records), 0)

    def test_create_record_airline(self):
        airline_record = AirlineRecord(id=115, company_name="Airline 22332")

        self.record_manager.records = [airline_record.to_dict()]
        self.record_manager.create_record(airline_record)
        print("Airline record ::: ", airline_record)
        self.assertEqual(len(self.record_manager.records), 1)
        self.assertEqual(self.record_manager.records[0]['id'], 115)
        self.assertEqual(self.record_manager.records[0]['company_name'], 'Airline 22332')

    def test_update_record_airline(self):
        airline_record = AirlineRecord(id=111, company_name="Airline 222")
        update_record = AirlineRecord(id=122, company_name="Boe Airline 234")

        print("Airline record original:::::: ", airline_record)
        self.record_manager.records = [update_record.to_dict()]
        self.record_manager.update_record(update_record)
        print("Airline record updated:::::: ", update_record)
        self.assertEqual(len(self.record_manager.records), 1)
        self.assertEqual(self.record_manager.records[0]['id'], 122)
        self.assertEqual(self.record_manager.records[0]['company_name'], 'Boe Airline 234')

    def test_search_record_airline(self):
        airline_record = AirlineRecord(id=122, company_name="Boe Airline 234")

        print("Airline record :::::: ", airline_record)
        self.record_manager.records = [airline_record.to_dict()]
        self.record_manager.search_record(122,'Airline')
        self.assertEqual(len(self.record_manager.records), 1)
        self.assertEqual(self.record_manager.records[0]['id'], 122)
        self.assertEqual(self.record_manager.records[0]['company_name'], 'Boe Airline 234')

    def test_delete_record_flight(self):
        airline_record = AirlineRecord(id=122, company_name="Boe Airline 234")

        self.record_manager.records = [airline_record.to_dict()]
        self.record_manager.delete_record(122, 'Airline')
        self.assertEqual(len(self.record_manager.records), 0)


if __name__ == '__main__':
    unittest.main()
