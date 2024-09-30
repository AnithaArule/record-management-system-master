"""This file manages the storage of the records.
From here the data structure will be loaded and saved from record.json"""
import json
from datetime import datetime
from typing import List, Dict
RECORDS_FILE_PATH = "record/record.jsonl"

def load_records() -> List[Dict]:
    """Load records from the JSON file."""
    try:
        with open(RECORDS_FILE_PATH, 'r') as file:
            records = json.load(file)
        return records
    except Exception as e:
        return []

def save_records(records: List) -> None:
    """Save records to the JSON file."""
    with open(RECORDS_FILE_PATH, 'w', encoding='utf-8') as file:
        json.dump([record for record in records], file, indent=2)