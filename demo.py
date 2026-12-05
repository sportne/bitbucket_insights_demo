import logging
import os
from atlassian import Bitbucket

# Configure logging to show DEBUG messages (including the curl command debug output)
logging.basicConfig(
    level=logging.DEBUG, format="%(asctime)s %(name)s %(levelname)s: %(message)s"
)


def demo_post_insights_report():
    url = os.environ["BITBUCKET_URL"]
    username = os.environ["BITBUCKET_USERNAME"]
    password = os.environ["BITBUCKET_PASSWORD"]
    project_key = os.environ["BITBUCKET_PROJECT"]
    repository_slug = os.environ["BITBUCKET_REPOSITORY"]
    commit_id = os.environ["BITBUCKET_COMMIT"]
    report_key = "demo-report"
    report_title = "Demo Insights Report"

    # Report parameters: one string field and one number field.
    report_params = {
        "details": "This is an example report",
        "result": "FAIL",
        "reporter": "Anonymous",
        "link": "http://some-url.org",
        "logo-url": "http://my-logo.org",
        "data": [{"title": "Example coverage", "type": "PERCENTAGE", "value": 85}],
    }

    # Initialize the Bitbucket API client.
    bb = Bitbucket(
        url=url,
        username=username,
        password=password,
    )

    # Create a code insights report.
    logging.info("Creating code insights report...")
    report = bb.create_code_insights_report(
        project_key=project_key,
        repository_slug=repository_slug,
        commit_id=commit_id,
        report_key=report_key,
        report_title=report_title,
        **report_params,
    )
    print("Created report:", report)

    # Prepare an annotation.
    annotations = [
        {
            "path": "some/path/to/file",
            "line": 32,
            "message": "Roses are red, Violets are blue, Unexpected { on line 32",
            "severity": "MEDIUM",
        }
    ]

    # Add the annotation(s) to the report.
    logging.info("Adding annotations to the report...")
    added = bb.add_code_insights_annotations_to_report(
        project_key=project_key,
        repository_slug=repository_slug,
        commit_id=commit_id,
        report_key=report_key,
        annotations=annotations,
    )
    print("Added annotations:", added)


if __name__ == "__main__":
    demo_post_insights_report()
