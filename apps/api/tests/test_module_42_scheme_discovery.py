from fastapi import FastAPI
from fastapi.testclient import TestClient

from dainik_sahayak_api.modules.scheme_discovery import router

app = FastAPI()
app.include_router(router)


def test_scheme_discovery_filters_user_supplied_listings_without_eligibility_claim():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_42/search", json={
            "query": "student", "jurisdiction": "West Bengal",
            "listings": [
                {"scheme_name": "Student Support Scheme", "jurisdiction": "West Bengal",
                 "category": "education", "official_source_url": "https://example.gov.in/scheme",
                 "published_or_updated": "2026-10-01"},
                {"scheme_name": "Student Support Scheme", "jurisdiction": "Other State",
                 "category": "education", "official_source_url": "https://example.gov.in/other",
                 "published_or_updated": "2026-10-01"}
            ]
        })
    assert response.status_code == 200
    data = response.json()
    assert data["match_count"] == 1
    assert data["matches"][0]["source_status"] == "user_supplied_unverified"
    assert data["eligibility_decision"] == "not_provided"
    assert data["application_submitted"] is False


def test_scheme_discovery_rejects_non_https_or_credential_bearing_source():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_42/search", json={
            "query": "student", "jurisdiction": "West Bengal",
            "listings": [{"scheme_name": "Student Support Scheme", "jurisdiction": "West Bengal",
                "category": "education", "official_source_url": "http://example.gov.in/scheme",
                "published_or_updated": "2026-10-01"}]
        })
    assert response.status_code == 422
