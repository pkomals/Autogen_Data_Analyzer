import unittest
from tempfile import TemporaryDirectory

from config.charts import prepare_workspace, list_charts


class ChartTests(unittest.TestCase):
    def test_later_task_does_not_replay_a_chart_or_replace_the_first_csv(self):
        with TemporaryDirectory() as root:
            with prepare_workspace(root, memoryview(b"first")) as first, \
                    prepare_workspace(root, memoryview(b"second")) as second:
                (first / "output.png").touch()
                self.assertEqual(list_charts(second), [])
                self.assertEqual((first / "data.csv").read_bytes(), b"first")
                self.assertEqual((second / "data.csv").read_bytes(), b"second")

            self.assertFalse(first.exists())
            self.assertFalse(second.exists())

    def test_multiple_named_charts(self):
        with TemporaryDirectory() as root:
            with prepare_workspace(root, memoryview(b"data")) as workspace:
                for name in ["trend.png", "bars.PNG", "notes.txt"]:
                    (workspace / name).touch()
                (workspace / "directory.png").mkdir()
                self.assertEqual([p.name for p in list_charts(workspace)], ["bars.PNG", "trend.png"])
