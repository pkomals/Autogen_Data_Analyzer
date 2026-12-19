import unittest
from contextlib import redirect_stderr
from io import StringIO

from unittest.mock import AsyncMock, Mock, patch

from main import main, parse_task


class TaskTests(unittest.TestCase):
    def test_original_example(self):
        self.assertIn("Titanic-Dataset.csv", parse_task([]))

    def test_custom_task(self):
        self.assertEqual(parse_task(["--task", "  Count rows in sales.csv  "]), "Count rows in sales.csv")

    def test_blank_task(self):
        with redirect_stderr(StringIO()), self.assertRaises(SystemExit) as error:
            parse_task(["--task", " "])
        self.assertEqual(error.exception.code, 2)


class TaskExecutionTests(unittest.IsolatedAsyncioTestCase):
    async def test_question_reaches_team(self):
        seen = []

        async def stream(*, task):
            seen.append(task)
            for message in ():
                yield message

        docker = Mock(start_docker_container=AsyncMock(), stop_docker_container=AsyncMock())
        teams = Mock()
        teams.getDataAnalyzerTeam.return_value.run_stream = stream
        with patch.dict("sys.modules", {
            "config.docker_util": docker,
            "models.openai_model_client": Mock(),
            "teams.analyzer_gpt": teams,
        }):
            await main("Count rows in sales.csv")
        self.assertEqual(seen, ["Count rows in sales.csv"])
        docker.stop_docker_container.assert_awaited_once()
