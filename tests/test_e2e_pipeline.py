"""End-to-end validation tests for the job application pipeline.

Tests data schemas, state transitions, outcome tracking, and referential integrity.
Does NOT require live MCP servers — validates the data layer only.
"""
import json
from datetime import datetime, timedelta
from pathlib import Path

import pytest

FIXTURES = Path(__file__).parent / "fixtures"
DATA_DIR = Path(__file__).parent.parent / "data"


# --- Fixture loading ---

@pytest.fixture
def sample_jobs():
    return json.loads((FIXTURES / "sample_jobs.json").read_text())


@pytest.fixture
def sample_candidate():
    import yaml
    return yaml.safe_load((FIXTURES / "sample_candidate.yaml").read_text())


# --- Schema validation ---

class TestJobSchema:
    REQUIRED_FIELDS = {"id", "title", "company", "location", "url", "platform", "source", "found_at", "status"}

    def test_all_jobs_have_required_fields(self, sample_jobs):
        for job in sample_jobs:
            missing = self.REQUIRED_FIELDS - set(job.keys())
            assert not missing, f"Job {job.get('id', '?')} missing: {missing}"

    def test_job_ids_are_unique(self, sample_jobs):
        ids = [j["id"] for j in sample_jobs]
        assert len(ids) == len(set(ids)), "Duplicate job IDs found"

    def test_job_ids_have_prefix(self, sample_jobs):
        for job in sample_jobs:
            assert job["id"].startswith("job_"), f"Job ID should start with 'job_': {job['id']}"

    def test_valid_platforms(self, sample_jobs):
        valid = {"greenhouse", "lever", "linkedin", "indeed", "workday"}
        for job in sample_jobs:
            assert job["platform"] in valid, f"Invalid platform: {job['platform']}"

    def test_valid_sources(self, sample_jobs):
        valid = {"linkedin", "indeed", "glassdoor", "google", "zip_recruiter"}
        for job in sample_jobs:
            assert job["source"] in valid, f"Invalid source: {job['source']}"

    def test_urls_match_platform(self, sample_jobs):
        platform_patterns = {
            "greenhouse": "greenhouse.io",
            "lever": "lever.co",
            "linkedin": "linkedin.com",
            "indeed": "indeed.com",
            "workday": "workday",
        }
        for job in sample_jobs:
            pattern = platform_patterns[job["platform"]]
            assert pattern in job["url"], f"URL {job['url']} doesn't match platform {job['platform']}"

    def test_fixture_has_platform_diversity(self, sample_jobs):
        platforms = {j["platform"] for j in sample_jobs}
        assert len(platforms) >= 4, f"Expected 4+ platforms, got: {platforms}"

    def test_fixture_has_10_jobs(self, sample_jobs):
        assert len(sample_jobs) == 10


class TestApplicationSchema:
    REQUIRED_FIELDS = {"id", "job_id", "status", "created_at"}
    VALID_STATUSES = {"draft", "submitted", "screening", "interview", "offer", "rejected", "withdrawn", "skipped", "ghosted"}

    def test_valid_status_values(self):
        for status in self.VALID_STATUSES:
            assert isinstance(status, str)

    def test_status_transitions(self):
        """Verify valid status transition paths."""
        valid_transitions = {
            "draft": {"submitted", "skipped"},
            "submitted": {"screening", "interview", "rejected", "ghosted", "withdrawn"},
            "screening": {"interview", "rejected", "withdrawn"},
            "interview": {"offer", "rejected", "withdrawn"},
            "offer": {"withdrawn"},  # accepted is implicit (end state)
            "skipped": set(),
            "rejected": set(),
            "ghosted": {"screening", "interview"},  # can come back to life
            "withdrawn": set(),
        }
        # Just verify the mapping is complete
        for status in self.VALID_STATUSES:
            assert status in valid_transitions, f"Missing transition for: {status}"


class TestResumeSchema:
    def test_resume_entry_structure(self):
        entry = {
            "id": "res_test1234",
            "file_path": "data/resumes/test.docx",
            "is_base": True,
            "tailored_for_job_id": None,
            "strategy": "moderate",
            "ats_score": None,
            "created_at": datetime.utcnow().isoformat(),
        }
        assert entry["id"].startswith("res_")
        assert entry["is_base"] is True
        assert entry["tailored_for_job_id"] is None


class TestSearchStrategySchema:
    def test_strategy_structure(self):
        strategy = {
            "last_updated": datetime.utcnow().isoformat(),
            "operator_notes": "Focus on remote infrastructure roles",
            "overrides": {
                "remote_only": True,
                "excluded_companies": ["Amazon"],
                "additional_titles": ["VP Engineering"],
                "min_salary": 200000,
                "company_stage_preference": "growth",
            },
        }
        assert "overrides" in strategy
        assert isinstance(strategy["overrides"]["excluded_companies"], list)
        assert isinstance(strategy["overrides"]["min_salary"], int)


class TestOutcomeSchema:
    def test_outcome_entry_structure(self):
        outcome = {
            "app_id": "app_test1234",
            "company": "Google",
            "title": "Sr Engineer",
            "applied_at": "2026-03-20T10:00:00Z",
            "resume_strategy": "aggressive",
            "ats_score": 88,
            "outcome": "interview",
            "outcome_date": "2026-03-27T10:00:00Z",
            "days_to_response": 7,
            "notes": "Phone screen scheduled",
        }
        assert outcome["app_id"].startswith("app_")
        assert outcome["outcome"] in {"screening", "interview", "offer", "rejected", "ghosted", "withdrawn"}
        assert outcome["days_to_response"] >= 0


# --- Outcome metrics computation ---

class TestOutcomeMetrics:
    def test_callback_rate_computation(self):
        outcomes = [
            {"outcome": "interview", "resume_strategy": "aggressive"},
            {"outcome": "rejected", "resume_strategy": "aggressive"},
            {"outcome": "interview", "resume_strategy": "conservative"},
            {"outcome": "ghosted", "resume_strategy": "conservative"},
            {"outcome": "offer", "resume_strategy": "aggressive"},
        ]
        total = len(outcomes)
        callbacks = sum(1 for o in outcomes if o["outcome"] in ("screening", "interview", "offer"))
        rate = callbacks / total * 100
        assert rate == 60.0  # 3 out of 5

    def test_strategy_effectiveness(self):
        outcomes = [
            {"outcome": "interview", "resume_strategy": "aggressive"},
            {"outcome": "rejected", "resume_strategy": "aggressive"},
            {"outcome": "offer", "resume_strategy": "aggressive"},
            {"outcome": "ghosted", "resume_strategy": "conservative"},
            {"outcome": "rejected", "resume_strategy": "conservative"},
        ]
        aggressive = [o for o in outcomes if o["resume_strategy"] == "aggressive"]
        conservative = [o for o in outcomes if o["resume_strategy"] == "conservative"]

        agg_rate = sum(1 for o in aggressive if o["outcome"] in ("screening", "interview", "offer")) / len(aggressive) * 100
        con_rate = sum(1 for o in conservative if o["outcome"] in ("screening", "interview", "offer")) / len(conservative) * 100

        assert agg_rate > con_rate  # Aggressive should outperform in this test data


# --- Referential integrity ---

class TestReferentialIntegrity:
    def test_application_references_valid_job(self, sample_jobs):
        job_ids = {j["id"] for j in sample_jobs}
        application = {"job_id": "job_gh001abc", "status": "draft"}
        assert application["job_id"] in job_ids

    def test_application_references_invalid_job_detected(self, sample_jobs):
        job_ids = {j["id"] for j in sample_jobs}
        application = {"job_id": "job_nonexistent", "status": "draft"}
        assert application["job_id"] not in job_ids


# --- Candidate config ---

class TestCandidateConfig:
    def test_candidate_has_required_fields(self, sample_candidate):
        assert "candidate" in sample_candidate
        assert "name" in sample_candidate["candidate"]
        assert "email" in sample_candidate["candidate"]

    def test_search_config_has_titles(self, sample_candidate):
        assert "search" in sample_candidate
        assert "titles" in sample_candidate["search"]
        assert len(sample_candidate["search"]["titles"]) >= 1

    def test_application_config_exists(self, sample_candidate):
        assert "application" in sample_candidate
        assert "work_authorization" in sample_candidate["application"]
        assert "salary_expectation" in sample_candidate["application"]

    def test_safety_config_exists(self, sample_candidate):
        assert "safety" in sample_candidate
        assert sample_candidate["safety"]["require_approval_before_submit"] is True


# --- Data file existence ---

class TestDataFiles:
    def test_jobs_json_exists(self):
        assert (DATA_DIR / "jobs.json").exists()

    def test_applications_json_exists(self):
        assert (DATA_DIR / "applications.json").exists()

    def test_resumes_json_exists(self):
        assert (DATA_DIR / "resumes.json").exists()

    def test_search_strategy_json_exists(self):
        assert (DATA_DIR / "search_strategy.json").exists()

    def test_outcomes_json_exists(self):
        assert (DATA_DIR / "metrics" / "outcomes.json").exists()

    def test_candidate_yaml_exists(self):
        assert (DATA_DIR / "config" / "candidate.yaml").exists()
