
import sys
from pathlib import Path

# Resolve the backend directory relative to this script's location so the
# test works wherever the project is cloned.
BACKEND = str(Path(__file__).resolve().parent.parent / "backend")
sys.path.insert(0, BACKEND)

from faq_matcher import FAQMatcher

m = FAQMatcher()
print(f"Loaded {len(m.faqs)} FAQs | threshold={m.threshold}")
print("=" * 70)

TESTS = [
    ("how do I apply for admission", True, 1),       # should match FAQ 1
    ("what is the tuition fee for btech", True, 11), # FAQ 11
    ("when are the semester exams", True, 15),       # FAQ 15
    ("can I borrow books from library", True, 23),   # FAQ 23
    ("which companies come for placement", True, 28),# FAQ 28
    ("hostel timing rules visitors", True, 21),      # FAQ 21
    ("how to pay fees online", True, 12),            # FAQ 12
    ("revaluation of exam paper", True, 18),         # FAQ 18
    ("xyzqwerty random unrelated gibberish zzz", False, None),  # fallback
    ("weather forecast today", False, None),         # fallback
]

all_ok = True
for query, should_match, expected_id in TESTS:
    r = m.match(query)
    matched = r["matched"]
    top = r["top_results"][0] if r["top_results"] else None
    top_id = top["id"] if top else None
    conf = r["confidence"]
    status = "OK" if matched == should_match else "FAIL"
    id_ok = "" if expected_id is None else (f"  expected_id={expected_id} top_id={top_id} {'OK' if top_id==expected_id else 'CHECK'}")
    if status == "FAIL" or (expected_id is not None and top_id != expected_id):
        all_ok = False
    print(f"[{status}] matched={matched} conf={conf:.3f} | {query[:40]}{id_ok}")

print("=" * 70)
print("ALL TESTS PASSED" if all_ok else "SOME TESTS FAILED")
sys.exit(0 if all_ok else 1)
