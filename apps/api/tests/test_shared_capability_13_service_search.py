import pytest

from dainik_sahayak_api.shared_capability_13_service_search import search_public_services


def test_search_returns_only_enabled_public_catalogue_fields():
    entries = [
        {"name": "Bank KYC", "description": "Update mobile number", "category": "finance",
         "visibility": "public", "enabled": True, "internal_owner": "private", "secret": "never"},
        {"name": "Hidden Service", "description": "private", "category": "finance",
         "visibility": "private", "enabled": True},
        {"name": "Disabled Service", "description": "inactive", "category": "finance",
         "visibility": "public", "enabled": False},
    ]
    result = search_public_services("bank mobile", entries, category="finance")
    assert result["result_count"] == 1
    assert result["results"] == [{"name": "Bank KYC", "description": "Update mobile number", "category": "finance"}]
    assert result["eligibility_or_availability_verified"] is False


def test_search_is_casefolded_and_deterministic():
    entries = [{"name": "বাংলা সহায়তা", "description": "Family Help", "category": "family",
                "visibility": "public", "enabled": True}]
    assert search_public_services("FAMILY help", entries)["result_count"] == 1


@pytest.mark.parametrize("kwargs", [
    {"query": "", "entries": []},
    {"query": "x", "entries": [], "limit": 0},
    {"query": "x", "entries": [], "limit": True},
    {"query": "x", "entries": [None]},
])
def test_search_rejects_invalid_query_or_limit(kwargs):
    with pytest.raises(ValueError):
        search_public_services(**kwargs)
