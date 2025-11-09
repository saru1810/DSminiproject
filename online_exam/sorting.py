# sorting.py
from typing import List
from models import Candidate

def insertion_sort_desc(arr: List[Candidate]) -> List[Candidate]:
    a = arr[:]  # copy
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j].score < key.score:
            a[j+1] = a[j]
            j -= 1
        a[j+1] = key
    return a

def quick_sort_desc(arr: List[Candidate]) -> List[Candidate]:
    if len(arr) <= 1:
        return arr[:]
    pivot = arr[len(arr) // 2].score
    left = [x for x in arr if x.score > pivot]
    mid = [x for x in arr if x.score == pivot]
    right = [x for x in arr if x.score < pivot]
    return quick_sort_desc(left) + mid + quick_sort_desc(right)
