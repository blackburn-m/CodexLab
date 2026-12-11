import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from app.service import list_tasks


class TaskSearchTests(unittest.TestCase):
    def test_search_matches_title_or_description_and_combines_with_status(self):
        tasks = [
            {"id": 1, "status": "open", "title": "Launch plan", "description": "Details"},
            {"id": 2, "status": "done", "title": "Review", "description": "LAUNCH notes"},
            {"id": 3, "status": "open", "title": "Other", "description": "Unrelated"},
        ]
        with tempfile.TemporaryDirectory() as directory:
            data_file = Path(directory) / "tasks.json"
            data_file.write_text(json.dumps(tasks), encoding="utf-8")
            with patch("app.store.DATA_FILE", data_file):
                self.assertEqual([t["id"] for t in list_tasks(q="aUnC")], [1, 2])
                self.assertEqual([t["id"] for t in list_tasks(status="open", q="launch")], [1])
                self.assertEqual([t["id"] for t in list_tasks(q="missing")], [])
                self.assertEqual([t["id"] for t in list_tasks()], [1, 2, 3])
                self.assertEqual([t["id"] for t in list_tasks(status="done")], [2])


if __name__ == "__main__":
    unittest.main()
