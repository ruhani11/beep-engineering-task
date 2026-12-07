"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)

def normalize_city(city):
    c = city.strip().lower()
    return CITY_ALIASES.get(c, c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return min(map(int, nums)) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city)."""
    seen, out = set(), []
    for j in jobs:
        k = (
            j["company"].strip().lower(),
            j["title"].strip().lower(),
            normalize_city(j["city"]).lower()
        )
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def fresher_feed(jobs):
    eligible_jobs = [j for j in jobs if is_fresher(j)]
    return [
        dict(j, city=normalize_city(j["city"]))
        for j in dedupe(eligible_jobs)
    ]
def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Return matching, deduplicated jobs, newest first."""
    if fresher_only:
        results = fresher_feed(jobs)
    else:
        results = [
            dict(j, city=normalize_city(j["city"]))
            for j in dedupe(jobs)
        ]

    if city is not None and city.strip():
        city = normalize_city(city)
        results = [j for j in results if j["city"] == city]

    if role_contains is not None and role_contains.strip():
        query = role_contains.strip().lower()
        results = [j for j in results if query in j["title"].strip().lower()]

    return sorted(results, key=lambda j: j["posted_on"], reverse=True)