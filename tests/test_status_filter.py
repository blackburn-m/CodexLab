import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from app.service import list_tasks


class StatusFilterTests(unittest.TestCase):
    def test_status_filter_returns_only_matching_tasks(self):
        tasks = [
            {"id": 1, "status": "open"},
            {"id": 2, "status": "done"},
            {"id": 3, "status": "open"},
        ]
        with tempfile.TemporaryDirectory() as directory:
            data_file = Path(directory) / "tasks.json"
            data_file.write_text(json.dumps(tasks), encoding="utf-8")
            with patch("app.store.DATA_FILE", data_file):
                self.assertEqual([task["id"] for task in list_tasks()], [1, 2, 3])
                self.assertEqual([task["id"] for task in list_tasks(status="open")], [1, 3])
                self.assertEqual([task["id"] for task in list_tasks(status="done")], [2])


if __name__ == "__main__":
    unittest.main()
