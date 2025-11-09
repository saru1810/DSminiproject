# cli.py
from models import Candidate
from utils import load_table, save_table, sample_populate
from sorting import quick_sort_desc, insertion_sort_desc
from search import binary_search_by_score

def pretty_print_list(arr):
    for i, c in enumerate(arr, start=1):
        print(f"{i}. {c.candidate_id} | {c.name} | {c.score}")

def main():
    ht = load_table()
    while True:
        print("\nOptions:\n 1-add\n 2-update_score\n 3-get\n 4-delete\n 5-merit_quick\n 6-merit_insert\n 7-search_score\n 8-sample\n 9-exit")
        choice = input("Choose: ").strip()
        if choice == '1':
            cid = input("id: ").strip()
            name = input("name: ").strip()
            try:
                score = float(input("score: ").strip())
            except ValueError:
                print("Invalid score.")
                continue
            ht.insert(Candidate(cid, name, score))
            save_table(ht)
            print("Inserted.")
        elif choice == '2':
            cid = input("id: ").strip()
            c = ht.get(cid)
            if not c:
                print("Not found.")
                continue
            try:
                new_score = float(input("new score: ").strip())
            except ValueError:
                print("Invalid score.")
                continue
            c.score = new_score
            ht.insert(c)
            save_table(ht)
            print("Updated.")
        elif choice == '3':
            cid = input("id: ").strip()
            c = ht.get(cid)
            if c:
                print(f"Found: {c.candidate_id} | {c.name} | {c.score}")
            else:
                print("Not found.")
        elif choice == '4':
            cid = input("id: ").strip()
            if ht.delete(cid):
                save_table(ht)
                print("Deleted.")
            else:
                print("Not found.")
        elif choice == '5':
            arr = quick_sort_desc(ht.all_candidates())
            pretty_print_list(arr)
        elif choice == '6':
            arr = insertion_sort_desc(ht.all_candidates())
            pretty_print_list(arr)
        elif choice == '7':
            try:
                target = float(input("Enter score to search: ").strip())
            except ValueError:
                print("Invalid score.")
                continue
            sorted_arr = quick_sort_desc(ht.all_candidates())
            idx = binary_search_by_score(sorted_arr, target)
            if idx is None:
                print("Score not found exactly.")
            else:
                print(f"Score found at rank {idx+1}: {sorted_arr[idx].candidate_id} | {sorted_arr[idx].name}")
        elif choice == '8':
            sample_populate(ht)
            print("Sample data created.")
        elif choice == '9':
            print("Bye.")
            break
        else:
            print("unknown")

if __name__ == '__main__':
    main()
