from copy import deepcopy

import pytest

from jobfeed.feed import search


@pytest.fixture
def jobs():
    return [
        {
            "id": "J1",
            "company": "Acme Labs",
            "title": "Data Analyst",
            "city": "PUNE",
            "experience": "0-2 yrs",
            "posted_on": "2026-11-10",
            "url": "https://example.com/1",
        },
        {
            "id": "J2",
            "company": "Orbit Tech",
            "title": "Backend Engineer",
            "city": "Pune",
            "experience": "1-3 years",
            "posted_on": "2026-11-20",
            "url": "https://example.com/2",
        },
        {
            "id": "J3",
            "company": "Nimbus Tech",
            "title": "DATA ANALYST",
            "city": " bangalore ",
            "experience": "Fresher",
            "posted_on": "2026-11-15",
            "url": "https://example.com/3",
        },
        {
            "id": "J4",
            "company": "Lotus Health",
            "title": "Senior Data Analyst",
            "city": "Pune",
            "experience": "3-5 years",
            "posted_on": "2026-11-25",
            "url": "https://example.com/4",
        },
        {
            "id": "J5",
            "company": "Pixel Foods",
            "title": "Marketing Intern",
            "city": "Remote",
            "experience": "Internship",
            "posted_on": "2026-11-12",
            "url": "https://example.com/5",
        },
    ]


def test_case_insensitive_filters(jobs):
    assert {j["id"] for j in search(jobs, city="pUnE")} == {"J1", "J2"}
    assert {j["id"] for j in search(jobs, role_contains="aNaLySt")} == {"J1", "J3"}


def test_city_alias_and_whitespace(jobs):
    result = search(
        jobs,
        city="  BANGALORE  ",
        role_contains="  analyst  "
    )

    assert [j["id"] for j in result] == ["J3"]
    assert result[0]["city"] == "Bengaluru"
    assert result == search(
        jobs,
        city="Bengaluru",
        role_contains="analyst"
    )


def test_combined_filters(jobs):
    result = search(jobs, city="Pune", role_contains="analyst")

    assert [j["id"] for j in result] == ["J1"]


def test_fresher_eligibility(jobs):
    assert {j["id"] for j in search(jobs)} == {
        "J1", "J2", "J3", "J5"
    }

    assert {j["id"] for j in search(jobs, fresher_only=False)} == {
        "J1", "J2", "J3", "J4", "J5"
    }


def test_conflicting_duplicate_eligibility(jobs):
    ineligible = dict(
        jobs[0],
        id="J6",
        experience="3-5 years"
    )

    result = search([ineligible, jobs[0]])

    assert [j["id"] for j in result] == ["J1"]


def test_deduplication_preserves_first_occurrence(jobs):
    duplicate = dict(
        jobs[2],
        id="J6",
        company=" NIMBUS TECH ",
        title="data analyst",
        city="Bengaluru",
        posted_on="2026-11-30",
        url="https://example.com/3?utm_source=feed",
    )

    for fresher_only in (True, False):
        result = search(
            [jobs[2], duplicate],
            fresher_only=fresher_only
        )

        assert result == [dict(jobs[2], city="Bengaluru")]


def test_newest_first(jobs):
    assert [j["id"] for j in search(jobs)] == [
        "J2", "J3", "J5", "J1"
    ]

    assert [j["id"] for j in search(jobs, fresher_only=False)] == [
        "J4", "J2", "J3", "J5", "J1"
    ]


def test_empty_input_and_no_matches(jobs):
    assert search([]) == []
    assert search([], fresher_only=False) == []
    assert search(jobs, city="InvalidCity") == []
    assert search(jobs, role_contains="astronaut") == []


def test_input_immutability(jobs):
    original = deepcopy(jobs)

    search(jobs, city="Bangalore")
    search(jobs, fresher_only=False)

    assert jobs == original