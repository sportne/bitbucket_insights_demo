import unittest
from unittest.mock import patch

from demo import demo_post_insights_report


class DemoTest(unittest.TestCase):
    @patch.dict("os.environ", {
        "BITBUCKET_URL": "https://bitbucket.example",
        "BITBUCKET_USERNAME": "demo",
        "BITBUCKET_PASSWORD": "test",
        "BITBUCKET_PROJECT": "PROJ",
        "BITBUCKET_REPOSITORY": "repo",
        "BITBUCKET_COMMIT": "abc",
    })
    @patch("demo.Bitbucket")
    def test_report_precedes_annotations(self, bitbucket):
        demo_post_insights_report()
        create, annotate = bitbucket.return_value.method_calls
        self.assertEqual(create[0], "create_code_insights_report")
        self.assertEqual(annotate[0], "add_code_insights_annotations_to_report")
        for key in ("project_key", "repository_slug", "commit_id", "report_key"):
            self.assertEqual(create.kwargs[key], annotate.kwargs[key])
