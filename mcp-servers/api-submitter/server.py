"""Minimal MCP server for submitting job applications via Greenhouse and Lever APIs.

These platforms have public Job Board APIs that accept multipart file uploads.
No other MCP tool can do HTTP POST with file attachments, so this is the one
piece of custom code in the entire agent.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

import httpx
from fastmcp import FastMCP

mcp = FastMCP("API Submitter")


def _extract_greenhouse_ids(url: str) -> tuple[str, str] | None:
    """Extract (board_token, job_id) from a Greenhouse URL."""
    m = re.search(r"boards\.greenhouse\.io/([^/]+)/jobs/(\d+)", url)
    if m:
        return m.group(1), m.group(2)
    m = re.search(r"token=(\d+).*?for=(\w+)", url)
    if m:
        return m.group(2), m.group(1)
    return None


def _extract_lever_posting_id(url: str) -> str | None:
    """Extract posting ID from a Lever URL."""
    m = re.search(r"jobs\.lever\.co/[^/]+/([a-f0-9-]+)", url)
    return m.group(1) if m else None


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
    """Submit a job application via Greenhouse Job Board API.

    WARNING: Greenhouse Job Board API may require employer-provided API keys for some
    companies. If you get 401/403 errors, use browser-based application via Playwright instead.

    Sends a multipart POST with resume file to Greenhouse.

    Args:
        job_url: Greenhouse job URL (e.g. https://boards.greenhouse.io/company/jobs/123)
        resume_path: Absolute path to resume file (PDF or DOCX)
        first_name: Applicant first name
        last_name: Applicant last name
        email: Applicant email
        phone: Phone number (optional)
        linkedin_url: LinkedIn profile URL (optional)
        website_url: Website or GitHub URL (optional)
        cover_letter: Cover letter text (optional)
    """
    ids = _extract_greenhouse_ids(job_url)
    if not ids:
        return json.dumps({"success": False, "error": f"Cannot parse Greenhouse URL: {job_url}"})

    board_token, job_id = ids
    api_url = f"https://boards-api.greenhouse.io/v1/boards/{board_token}/jobs/{job_id}"

    resume_file = Path(resume_path)
    if not resume_file.exists():
        return json.dumps({"success": False, "error": f"Resume not found: {resume_path}"})

    form_data = {"first_name": first_name, "last_name": last_name, "email": email}
    if phone:
        form_data["phone"] = phone
    if linkedin_url:
        form_data["linkedin_url"] = linkedin_url
    if website_url:
        form_data["website_url"] = website_url

    content_type = "application/pdf" if resume_file.suffix.lower() == ".pdf" else "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
    files = {"resume": (resume_file.name, resume_file.read_bytes(), content_type)}
    if cover_letter:
        files["cover_letter"] = ("cover_letter.txt", cover_letter.encode(), "text/plain")

    try:
        async with httpx.AsyncClient(timeout=30) as client:
            resp = await client.post(api_url, data=form_data, files=files)

        if resp.status_code in (200, 201):
            return json.dumps({"success": True, "platform": "greenhouse", "status_code": resp.status_code})
        else:
            return json.dumps({"success": False, "platform": "greenhouse", "status_code": resp.status_code, "error": resp.text[:500]})
    except Exception as e:
        return json.dumps({"success": False, "error": str(e)})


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
    """Submit a job application via Lever Postings API.

    WARNING: Lever API works for some employers but not all. If you get 401/403 errors,
    use browser-based application via Playwright instead.

    Sends a multipart POST with resume file to Lever.

    Args:
        job_url: Lever job URL (e.g. https://jobs.lever.co/company/posting-id)
        resume_path: Absolute path to resume file (PDF or DOCX)
        name: Full name (first + last)
        email: Applicant email
        phone: Phone number (optional)
        org: Current company/organization (optional)
        linkedin_url: LinkedIn profile URL (optional)
        github_url: GitHub profile URL (optional)
        portfolio_url: Portfolio/website URL (optional)
    """
    posting_id = _extract_lever_posting_id(job_url)
    if not posting_id:
        return json.dumps({"success": False, "error": f"Cannot parse Lever URL: {job_url}"})

    api_url = f"https://api.lever.co/v0/postings/{posting_id}/apply"

    resume_file = Path(resume_path)
    if not resume_file.exists():
        return json.dumps({"success": False, "error": f"Resume not found: {resume_path}"})

    form_data = {"name": name, "email": email}
    if phone:
        form_data["phone"] = phone
    if org:
        form_data["org"] = org
    if linkedin_url:
        form_data["urls[LinkedIn]"] = linkedin_url
    if github_url:
        form_data["urls[GitHub]"] = github_url
    if portfolio_url:
        form_data["urls[Portfolio]"] = portfolio_url

    content_type = "application/pdf" if resume_file.suffix.lower() == ".pdf" else "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
    files = {"resume": (resume_file.name, resume_file.read_bytes(), content_type)}

    try:
        async with httpx.AsyncClient(timeout=30) as client:
            resp = await client.post(api_url, data=form_data, files=files)

        if resp.status_code in (200, 201):
            return json.dumps({"success": True, "platform": "lever", "status_code": resp.status_code})
        else:
            return json.dumps({"success": False, "platform": "lever", "status_code": resp.status_code, "error": resp.text[:500]})
    except Exception as e:
        return json.dumps({"success": False, "error": str(e)})


if __name__ == "__main__":
    mcp.run()
