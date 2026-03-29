"""Tests for the API submitter MCP server."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "mcp-servers" / "api-submitter"))

from server import _extract_greenhouse_ids, _extract_lever_posting_id


class TestGreenhouseUrlParsing:
    def test_standard_url(self):
        url = "https://boards.greenhouse.io/acmecorp/jobs/4567890"
        result = _extract_greenhouse_ids(url)
        assert result == ("acmecorp", "4567890")

    def test_embed_url(self):
        url = "https://job-boards.greenhouse.io/embed/job_app?token=4567890&for=acmecorp"
        result = _extract_greenhouse_ids(url)
        assert result == ("acmecorp", "4567890")

    def test_invalid_url(self):
        assert _extract_greenhouse_ids("https://google.com") is None
        assert _extract_greenhouse_ids("https://boards.greenhouse.io/acme") is None
        assert _extract_greenhouse_ids("") is None


class TestLeverUrlParsing:
    def test_standard_url(self):
        url = "https://jobs.lever.co/acmecorp/abcd1234-ef56-7890-abcd-ef1234567890"
        result = _extract_lever_posting_id(url)
        assert result == "abcd1234-ef56-7890-abcd-ef1234567890"

    def test_with_apply_path(self):
        url = "https://jobs.lever.co/acmecorp/abcd1234-ef56-7890-abcd-ef1234567890/apply"
        result = _extract_lever_posting_id(url)
        assert result == "abcd1234-ef56-7890-abcd-ef1234567890"

    def test_invalid_url(self):
        assert _extract_lever_posting_id("https://google.com") is None
        assert _extract_lever_posting_id("https://jobs.lever.co/acme") is None
        assert _extract_lever_posting_id("") is None
