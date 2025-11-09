from flask import Flask, render_template, request, redirect, url_for
import json
import statistics
import os

app = Flask(__name__)

DATA_FILE = os.path.join(os.path.dirname(__file__), "candidates.json")


# ---------- Helper Functions ----------

def load_candidates():
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def save_candidates(cands):
    with open(DATA_FILE, "w") as f:
        json.dump(cands, f, indent=4)


# ---------- DATA STRUCTURE FUNCTIONS ----------

# Hash Table (Dictionary) for Fast Lookup
def build_hash_table(candidates):
    hash_table = {}
    for cand in candidates:
        hash_table[cand["candidate_id"]] = cand
    return hash_table

def find_candidate_by_id(hash_table, candidate_id):
    return hash_table.get(candidate_id, None)


# Quick Sort Algorithm for Sorting by Score (Descending)
def quick_sort(candidates):
    if len(candidates) <= 1:
        return candidates
    pivot = candidates[0]
    left = [x for x in candidates[1:] if x['score'] > pivot['score']]
    right = [x for x in candidates[1:] if x['score'] <= pivot['score']]
    return quick_sort(left) + [pivot] + quick_sort(right)


# ---------- Routes ----------

@app.route('/')
def index():
    cands = load_candidates()
    cands = quick_sort(cands)  # Using Quick Sort instead of built-in sort
    return render_template('index.html', cands=cands)


@app.route("/add", methods=["GET", "POST"])
def add_candidate():
    candidates = load_candidates()

    if request.method == "POST":
        # Auto-generate unique ID
        if candidates:
            last_id = max(int(c["candidate_id"][1:]) for c in candidates if c["candidate_id"][1:].isdigit())
            new_id = f"C{last_id + 1:03d}"
        else:
            new_id = "C001"

        # Get form data
        new_candidate = {
            "candidate_id": new_id,
            "name": request.form["name"],
            "score": float(request.form["score"]),
            "extra": {}
        }

        # Save candidate
        candidates.append(new_candidate)
        save_candidates(candidates)
        return redirect(url_for("index"))

    # GET method → Show form page
    return render_template("add.html")


@app.route('/edit/<candidate_id>', methods=['GET', 'POST'])
def edit_candidate(candidate_id):
    cands = load_candidates()
    hash_table = build_hash_table(cands)
    cand = find_candidate_by_id(hash_table, candidate_id)

    if not cand:
        return "Candidate not found", 404

    if request.method == 'POST':
        cand['name'] = request.form['name']
        cand['score'] = float(request.form['score'])
        save_candidates(list(hash_table.values()))
        return redirect(url_for('index'))

    return render_template('edit.html', cand=cand)


@app.route('/delete/<candidate_id>')
def delete_candidate(candidate_id):
    cands = load_candidates()
    cands = [c for c in cands if c["candidate_id"] != candidate_id]
    save_candidates(cands)
    return redirect(url_for('index'))


# 🔍 SEARCH (Uses Hash Table for Fast Lookup)

@app.route('/search', methods=['GET', 'POST'])
def search_candidate():
    candidates = load_candidates()  # ✅ load from JSON file
    candidate = None
    error = None

    if request.method == 'POST':
        search_id = request.form['id'].strip().upper()  # accept both c001 and C001

        # Search for matching ID
        candidate = next((c for c in candidates if c['candidate_id'] == search_id), None)

        if not candidate:
            error = "❌ No candidate found with that ID."

    return render_template('search.html', candidate=candidate, error=error)



# 🏆 TOP SCORER (Uses Quick Sort)
@app.route('/top')
def top_candidate():
    cands = load_candidates()
    if not cands:
        return render_template('top.html', cands=None)
    sorted_cands = quick_sort(cands)
    top_score = sorted_cands[0]['score']
    top_cands = [c for c in sorted_cands if c['score'] == top_score]
    return render_template('top.html', cands=top_cands, score=top_score)


# 📊 AVERAGE SCORE
@app.route('/average')
def average_score():
    cands = load_candidates()
    avg = round(statistics.mean(c['score'] for c in cands), 2) if cands else 0
    return render_template('average.html', average=avg)


# ⬇️ SORTED LIST (Using Quick Sort)
@app.route('/sort')
def sort_candidates():
    cands = load_candidates()
    sorted_cands = quick_sort(cands)
    return render_template('sorted.html', cands=sorted_cands)

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')



# ---------- Main ----------
if __name__ == "__main__":
    app.run(debug=True)
