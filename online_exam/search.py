# search.py
from typing import List, Optional
from models import Candidate

def binary_search_by_score(sorted_arr: List[Candidate], target_score: float) -> Optional[int]:
    lo, hi = 0, len(sorted_arr) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if sorted_arr[mid].score == target_score:
            return mid  # index in sorted list
        elif sorted_arr[mid].score < target_score:
            hi = mid - 1
        else:
            lo = mid + 1
    return None
