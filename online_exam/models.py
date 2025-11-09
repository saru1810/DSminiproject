# models.py
import json
from dataclasses import dataclass, asdict
from typing import List, Optional

@dataclass
class Candidate:
    candidate_id: str
    name: str
    score: float = 0.0
    extra: dict = None

    def to_dict(self):
        d = asdict(self)
        if self.extra is None:
            d['extra'] = {}
        return d

class HashTable:
    def __init__(self, size=101):
        self.size = size
        self.table: List[List[Candidate]] = [[] for _ in range(size)]
        self.count = 0

    def _hash(self, key: str) -> int:
        # polynomial rolling hash (simple, deterministic)
        h = 0
        p = 53
        m = self.size
        for ch in key:
            h = (h * p + ord(ch)) % m
        return h

    def insert(self, candidate: Candidate):
        idx = self._hash(candidate.candidate_id)
        bucket = self.table[idx]
        for i, c in enumerate(bucket):
            if c.candidate_id == candidate.candidate_id:
                bucket[i] = candidate
                return
        bucket.append(candidate)
        self.count += 1

    def get(self, candidate_id: str) -> Optional[Candidate]:
        idx = self._hash(candidate_id)
        for c in self.table[idx]:
            if c.candidate_id == candidate_id:
                return c
        return None

    def delete(self, candidate_id: str) -> bool:
        idx = self._hash(candidate_id)
        bucket = self.table[idx]
        for i, c in enumerate(bucket):
            if c.candidate_id == candidate_id:
                bucket.pop(i)
                self.count -= 1
                return True
        return False

    def all_candidates(self) -> List[Candidate]:
        res = []
        for bucket in self.table:
            res.extend(bucket)
        return res

    def to_json(self, path):
        arr = [c.to_dict() for c in self.all_candidates()]
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(arr, f, indent=2)

    def load_json(self, path):
        try:
            with open(path, 'r', encoding='utf-8') as f:
                arr = json.load(f)
            for item in arr:
                cand = Candidate(item['candidate_id'], item['name'], item.get('score', 0.0), item.get('extra', {}))
                self.insert(cand)
        except FileNotFoundError:
            pass
