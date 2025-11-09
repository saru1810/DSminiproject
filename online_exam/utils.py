# utils.py
import os
from models import HashTable, Candidate

DATA_PATH = os.path.join('data', 'candidates.json')

def load_table() -> HashTable:
    ht = HashTable()
    os.makedirs('data', exist_ok=True)
    ht.load_json(DATA_PATH)
    return ht

def save_table(ht: HashTable):
    os.makedirs('data', exist_ok=True)
    ht.to_json(DATA_PATH)

def sample_populate(ht: HashTable):
    sample = [
        Candidate("C001", "Asha", 78.5),
        Candidate("C002", "Rahul", 85.0),
        Candidate("C003", "Maya", 92.0),
        Candidate("C004", "Karthik", 67.0),
        Candidate("C005", "Priya", 85.0),
    ]
    for s in sample:
        ht.insert(s)
    save_table(ht)
