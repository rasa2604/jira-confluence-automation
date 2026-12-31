import importlib.util
import io
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import Mock, patch


spec = importlib.util.spec_from_file_location("create_jira_jql", Path(__file__).with_name("create-jira-jql.py"))
jira = importlib.util.module_from_spec(spec)
spec.loader.exec_module(jira)


def response(page):
    result = Mock(status_code=200)
    result.json.return_value = page
    return result


class JiraSearchTests(unittest.TestCase):
    def test_fetches_all_pages_with_active_sprint_or_recent_updates(self):
        session = Mock()
        session.post.side_effect = [
            response({"issues": [{"key": "ABC-1"}], "nextPageToken": "next"}),
            response({"issues": [{"key": "ABC-2"}], "isLast": True}),
        ]

        self.assertEqual(
            jira.fetch_issues(session, "https://example.atlassian.net", "ABC"),
            [{"key": "ABC-1"}, {"key": "ABC-2"}],
        )
        first = session.post.call_args_list[0]
        self.assertEqual(first.args[0], "https://example.atlassian.net/rest/api/3/search/jql")
        self.assertEqual(first.kwargs["json"]["jql"], 'project = "ABC" AND (sprint in openSprints() OR updated >= "-7d")')
        self.assertNotIn("nextPageToken", first.kwargs["json"])
        self.assertEqual(session.post.call_args_list[1].kwargs["json"]["nextPageToken"], "next")
        self.assertFalse(first.kwargs["allow_redirects"])

    def test_rejects_repeated_pagination_token(self):
        session = Mock()
        session.post.side_effect = [
            response({"issues": [], "nextPageToken": "same"}),
            response({"issues": [], "nextPageToken": "same"}),
        ]
        with self.assertRaisesRegex(ValueError, "repeated page token"):
            jira.fetch_issues(session, "https://example.atlassian.net", "ABC")

    def test_rejects_missing_pagination_token(self):
        session = Mock()
        session.post.return_value = response({"issues": [], "isLast": False})
        with self.assertRaisesRegex(ValueError, "did not supply a page token"):
            jira.fetch_issues(session, "https://example.atlassian.net", "ABC")

    def test_rejects_project_key_containing_jql(self):
        with self.assertRaises(jira.argparse.ArgumentTypeError):
            jira.project_key('ABC" OR project = OTHER')

    def test_failed_second_page_produces_no_partial_output(self):
        session = Mock()
        session.headers = {}
        session.__enter__ = Mock(return_value=session)
        session.__exit__ = Mock(return_value=False)
        session.post.side_effect = [
            response({"issues": [{"key": "ABC-1"}], "nextPageToken": "next"}),
            jira.requests.ConnectionError("network unavailable"),
        ]
        environment = {
            "JIRA_BASE_URL": "https://example.atlassian.net",
            "JIRA_EMAIL": "test@example.com",
            "JIRA_API_TOKEN": "test-token",
        }
        stdout, stderr = io.StringIO(), io.StringIO()
        with patch.object(jira.sys, "argv", ["create-jira-jql.py", "ABC"]), \
             patch.dict(jira.os.environ, environment, clear=True), \
             patch.object(jira, "load_dotenv"), \
             patch.object(jira.requests, "Session", return_value=session), \
             redirect_stdout(stdout), redirect_stderr(stderr):
            with self.assertRaises(SystemExit) as exc:
                jira.main()
        self.assertEqual(exc.exception.code, 1)
        self.assertEqual(stdout.getvalue(), "")
        self.assertIn("network unavailable", stderr.getvalue())


if __name__ == "__main__":
    unittest.main()
