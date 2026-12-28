"""Deterministic tests for Workforce-Gap-Analyzer skill extraction, scoring, and Flask API."""

from __future__ import annotations

import io

import app as wga


def test_extract_skills_and_experience():
    resume = "Senior engineer with 5+ years of experience in Python, SQL, Docker, and AWS."
    skills = set(wga.extract_skills_from_text(resume))
    assert {"python", "sql", "docker", "aws"}.issubset(skills)
    assert wga.extract_years_experience(resume) == 5
    assert wga.extract_years_experience("Experience of 3 years building services") == 3
    assert wga.extract_years_experience("Fresh graduate portfolio") == 0


def test_score_job_weighting_and_bounds():
    job = {"skills": ["Python", "SQL", "Docker", "AWS"], "experience": "2-5 yrs"}
    perfect = wga.score_job(job, ["python", "sql", "docker", "aws"], 4)
    assert perfect["skill_match"] == 100
    assert perfect["experience_match"] == 100
    assert perfect["overall_score"] == 100

    partial = wga.score_job(job, ["python", "sql"], 1)
    assert partial["skill_match"] == 50
    assert partial["experience_match"] == 60
    assert partial["overall_score"] == int(50 * 0.6 + 60 * 0.4)

    empty_skills = wga.score_job({"skills": [], "experience": "0-2 yrs"}, ["python"], 0)
    assert empty_skills["skill_match"] == 0
    assert empty_skills["experience_match"] == 50


def test_city_and_resource_endpoints():
    client = wga.app.test_client()
    r_cities = client.get("/api/cities")
    assert r_cities.status_code == 200
    cities = r_cities.get_json()["cities"]
    assert len(cities) > 0
    sample_city = cities[0]

    for route in ("jobs", "companies", "startups", "officers"):
        ok = client.get(f"/api/{route}/{sample_city}")
        assert ok.status_code == 200
        assert ok.get_json()["city"] == sample_city

        missing = client.get(f"/api/{route}/atlantis_unknown_city")
        assert missing.status_code == 404


def test_upload_resume_txt_and_validation_errors():
    client = wga.app.test_client()
    city = client.get("/api/cities").get_json()["cities"][0]

    # Missing file
    assert client.post("/api/upload-resume", data={"city": city}).status_code == 400
    # Missing city
    assert (
        client.post(
            "/api/upload-resume",
            data={"resume": (io.BytesIO(b"Python SQL"), "resume.txt")},
            content_type="multipart/form-data",
        ).status_code
        == 400
    )
    # Unknown city
    assert (
        client.post(
            "/api/upload-resume",
            data={"city": "unknown_city", "resume": (io.BytesIO(b"Python SQL"), "resume.txt")},
            content_type="multipart/form-data",
        ).status_code
        == 404
    )
    # Empty resume
    assert (
        client.post(
            "/api/upload-resume",
            data={"city": city, "resume": (io.BytesIO(b"   "), "resume.txt")},
            content_type="multipart/form-data",
        ).status_code
        == 400
    )

    # Valid TXT resume
    content = b"Backend engineer with 4 years of experience in Python, SQL, React, AWS, Docker."
    resp = client.post(
        "/api/upload-resume",
        data={"city": city, "resume": (io.BytesIO(content), "resume.txt")},
        content_type="multipart/form-data",
    )
    assert resp.status_code == 200
    body = resp.get_json()
    assert body["city"] == city
    assert body["experience_years"] == 4
    assert body["total_jobs_analyzed"] > 0
    assert len(body["recommendations"]) <= 10
    scores = [r["overall_score"] for r in body["recommendations"]]
    assert scores == sorted(scores, reverse=True)


def test_analyze_endpoint():
    client = wga.app.test_client()
    city = client.get("/api/cities").get_json()["cities"][0]

    ok = client.post("/analyze", json={"data": city})
    assert ok.status_code == 200
    assert "Workforce Gap Analysis" in ok.get_json()["result"]

    assert client.post("/analyze", json={"data": ""}).status_code == 400
    assert client.post("/analyze", json={"data": "not_a_real_city"}).status_code == 404
