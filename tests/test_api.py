from fastapi.testclient import TestClient

from main import app


client = TestClient(app)


def test_get_jobs():
    response = client.get("/jobs")

    assert response.status_code == 200

    jobs = response.json()

    assert isinstance(jobs, list)
    assert len(jobs) == 176

    dates = [j["posted_on"] for j in jobs]

    assert dates == sorted(dates, reverse=True)


def test_combined_query_parameters():
    response = client.get(
        "/jobs",
        params={"city": "PUNE", "q": "ANALYST"}
    )

    assert response.status_code == 200

    jobs = response.json()

    assert len(jobs) == 1
    assert jobs[0]["id"] == "J156"
    assert jobs[0]["title"] == "Data Analyst"
    assert jobs[0]["company"] == "Acme Labs"
    assert jobs[0]["city"] == "Pune"


def test_all_experience_levels():
    response = client.get(
        "/jobs",
        params={"fresher_only": "false"}
    )

    assert response.status_code == 200

    jobs = response.json()

    assert len(jobs) == 231
    assert any(j["experience"] == "3-5 years" for j in jobs)


def test_no_matching_jobs():
    response = client.get(
        "/jobs",
        params={"city": "InvalidCity"}
    )

    assert response.status_code == 200
    assert response.json() == []


def test_invalid_boolean_query_parameter():
    response = client.get(
        "/jobs",
        params={"fresher_only": "invalid"}
    )

    assert response.status_code == 422