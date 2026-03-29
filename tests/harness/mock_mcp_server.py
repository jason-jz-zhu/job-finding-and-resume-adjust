"""Mock MCP server that replaces all 3 real MCP servers for testing.

Returns canned fixture data instead of making real HTTP/scraping calls.
Config-driven: reads mock_config.json to determine responses per tool.

Usage:
  python tests/harness/mock_mcp_server.py --config tests/harness/mock_config.json
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from fastmcp import FastMCP

mcp = FastMCP("Mock MCP Server")

_config: dict = {}
_fixtures_dir = Path(__file__).parent / "fixtures"


def _load_response(tool_name: str) -> str:
    """Load canned response for a tool from config."""
    tool_cfg = _config.get(tool_name, {})

    if "response_file" in tool_cfg:
        filepath = Path(tool_cfg["response_file"])
        if not filepath.is_absolute():
            filepath = _fixtures_dir / filepath
        return filepath.read_text()

    if "response" in tool_cfg:
        resp = tool_cfg["response"]
        return json.dumps(resp) if not isinstance(resp, str) else resp

    return json.dumps({"error": f"No mock configured for tool: {tool_name}"})


# --- jobspy tools ---

@mcp.tool()
async def scrape_jobs(
    site_name: list[str] | None = None,
    search_term: str = "",
    location: str = "",
    results_wanted: int = 20,
    hours_old: int = 72,
    country_indeed: str = "USA",
) -> str:
    """Mock: Search for jobs across platforms. Returns fixture data."""
    return _load_response("scrape_jobs")


# --- api-submitter tools ---

@mcp.tool()
async def submit_greenhouse(
    job_url: str,
    resume_path: str,
    first_name: str,
    last_name: str,
    email: str,
    phone: str = "",
    linkedin_url: str = "",
    website_url: str = "",
    cover_letter: str = "",
) -> str:
    """Mock: Submit application via Greenhouse API."""
    resp = json.loads(_load_response("submit_greenhouse"))
    resp["submitted_params"] = {
        "job_url": job_url,
        "resume_path": resume_path,
        "first_name": first_name,
        "last_name": last_name,
        "email": email,
    }
    return json.dumps(resp)


@mcp.tool()
async def submit_lever(
    job_url: str,
    resume_path: str,
    name: str,
    email: str,
    phone: str = "",
    org: str = "",
    linkedin_url: str = "",
    github_url: str = "",
    portfolio_url: str = "",
) -> str:
    """Mock: Submit application via Lever API."""
    resp = json.loads(_load_response("submit_lever"))
    resp["submitted_params"] = {
        "job_url": job_url,
        "resume_path": resume_path,
        "name": name,
        "email": email,
    }
    return json.dumps(resp)


# --- playwright tools ---

@mcp.tool()
async def browser_navigate(url: str) -> str:
    """Mock: Navigate browser to URL."""
    return json.dumps({"status": "navigated", "url": url, "title": "Mock Page"})


@mcp.tool()
async def browser_snapshot() -> str:
    """Mock: Capture page accessibility tree."""
    return _load_response("browser_snapshot")


@mcp.tool()
async def browser_click(ref: str) -> str:
    """Mock: Click an element."""
    return json.dumps({"status": "clicked", "ref": ref})


@mcp.tool()
async def browser_type(ref: str, text: str) -> str:
    """Mock: Type text into a field."""
    return json.dumps({"status": "typed", "ref": ref, "text": text})


@mcp.tool()
async def browser_select(ref: str, values: list[str]) -> str:
    """Mock: Select dropdown option."""
    return json.dumps({"status": "selected", "ref": ref, "values": values})


@mcp.tool()
async def browser_screenshot() -> str:
    """Mock: Capture screenshot."""
    return json.dumps({"status": "screenshot_captured", "path": "/tmp/mock_screenshot.png"})


@mcp.tool()
async def browser_press_key(key: str) -> str:
    """Mock: Press a keyboard key."""
    return json.dumps({"status": "key_pressed", "key": key})


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default=str(Path(__file__).parent / "mock_config.json"))
    args = parser.parse_args()

    config_path = Path(args.config)
    if config_path.exists():
        _config = json.loads(config_path.read_text())

    mcp.run()
