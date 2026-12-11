import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from app.service import complete_task, get_task


class TaskCompletionTests(unittest.TestCase):
    def test_completed_task_is_persisted_and_other_tasks_are_unchanged(self):
        tasks = [
            {"id": 1, "status": "open", "completed_at": None},
            {"id": 2, "status": "open", "completed_at": None},
        ]
        with tempfile.TemporaryDirectory() as directory:
            data_file = Path(directory) / "tasks.json"
            data_file.write_text(json.dumps(tasks), encoding="utf-8")
            with patch("app.store.DATA_FILE", data_file):
                completed = complete_task(1)
                fetched = get_task(1)
                self.assertEqual(fetched["status"], "done")
                self.assertIsNotNone(fetched["completed_at"])
                self.assertEqual(fetched, completed)
                self.assertEqual(get_task(2), tasks[1])
                self.assertIsNone(complete_task(999))


if __name__ == "__main__":
    unittest.main()
