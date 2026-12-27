import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from glue_job import clean


def test_clean_dedupes_and_drops_null_users():
    rows = [
        {"event_id": "e1", "user_id": "u1", "event_type": "click", "event_date": "2026-01-01"},
        {"event_id": "e1", "user_id": "u1", "event_type": "click", "event_date": "2026-01-01"},
        {"event_id": "e2", "user_id": "", "event_type": "view", "event_date": "2026-01-01"},
    ]
    assert len(clean(rows)) == 1
