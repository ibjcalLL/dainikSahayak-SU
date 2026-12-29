from contextlib import contextmanager
from types import SimpleNamespace

from fastapi.testclient import TestClient

from dainik_sahayak_api import main


class FakeResult:
    def __init__(self, rows):
        self._rows = rows

    def __iter__(self):
        return iter(
            [SimpleNamespace(_mapping=row, **row) if isinstance(row, dict) else row for row in self._rows]
        )

    def first(self):
        return next(iter(self), None)


class FakeConnection:
    def __init__(self, rows_by_query):
        self._rows_by_query = rows_by_query

    def execute(self, statement, params=None):
        query = str(statement)
        params = params or {}
        if "FROM service_module_catalog" in query:
            return FakeResult(self._rows_by_query["modules"])
        if "FROM shared_capability_catalog" in query:
            rows = self._rows_by_query["capabilities"]
            if "WHERE capability_id = :capability_id" in query:
                requested_id = params["capability_id"]
                rows = [row for row in rows if row.capability_id == requested_id]
            if "CAST(:lifecycle_status AS text)" in query and params.get("lifecycle_status") is not None:
                requested_status = params["lifecycle_status"]
                rows = [row for row in rows if row.lifecycle_status == requested_status]
            return FakeResult(rows)
        raise AssertionError(f"Unexpected catalogue query: {query}")


class FakeEngine:
    def __init__(self, rows_by_query):
        self._rows_by_query = rows_by_query

    @contextmanager
    def connect(self):
        yield FakeConnection(self._rows_by_query)

    def dispose(self):
        return None


def test_module_catalogue_returns_all_102_seeded_modules(monkeypatch):
    rows = [
        {"module_code": f"mod_{number:02d}", "display_name": f"Module {number}", "lifecycle_status": "planned"}
        for number in range(1, 103)
    ]
    monkeypatch.setattr(main, "engine", FakeEngine({"modules": rows, "capabilities": []}))

    payload = main.list_service_modules()

    assert len(payload["modules"]) == 102
    assert payload["modules"][0]["module_code"] == "mod_01"
    assert payload["modules"][-1]["module_code"] == "mod_102"
    assert all(module["lifecycle_status"] == "planned" for module in payload["modules"])


def test_shared_capability_catalogue_returns_all_38_seeded_capabilities(monkeypatch):
    rows = [
        SimpleNamespace(
            capability_id=number,
            display_name=f"Capability {number}",
            lifecycle_status="planned",
        )
        for number in range(1, 39)
    ]
    monkeypatch.setattr(main, "engine", FakeEngine({"modules": [], "capabilities": rows}))

    payload = main.list_shared_capabilities()

    assert len(payload["capabilities"]) == 38
    assert payload["capabilities"][0]["capability_id"] == "01"
    assert payload["capabilities"][-1]["capability_id"] == "38"
    assert all(item["lifecycle_status"] == "planned" for item in payload["capabilities"])


def test_service_catalog_search_matches_module_code_and_name(monkeypatch):
    rows = [
        {"module_code": "mod_01", "display_name": "Leave Application (School / Office)", "lifecycle_status": "planned"},
        {"module_code": "mod_10", "display_name": "Loan EMI & Total Interest Calculator", "lifecycle_status": "planned"},
        {"module_code": "mod_11", "display_name": "Example Other Service", "lifecycle_status": "planned"},
    ]
    monkeypatch.setattr(main, "engine", FakeEngine({"modules": rows, "capabilities": []}))

    by_name = main.search_service_catalog("loan")
    by_code = main.search_service_catalog("mod_01")

    assert [item["module_code"] for item in by_name["results"]] == ["mod_10"]
    assert [item["module_code"] for item in by_code["results"]] == ["mod_01"]
    assert by_name["results"][0]["lifecycle_status"] == "planned"



def test_capability_search_matches_id_and_name(monkeypatch):
    rows = [
        SimpleNamespace(capability_id=9, display_name="Daily reminders and intelligent notifications", lifecycle_status="planned"),
        SimpleNamespace(capability_id=13, display_name="Search across all services", lifecycle_status="planned"),
    ]
    monkeypatch.setattr(main, "engine", FakeEngine({"modules": [], "capabilities": rows}))

    by_name = main.search_shared_capabilities("reminders")
    by_id = main.search_shared_capabilities("13")

    assert [item["capability_id"] for item in by_name["results"]] == ["09"]
    assert [item["capability_id"] for item in by_id["results"]] == ["13"]
    assert by_name["results"][0]["lifecycle_status"] == "planned"



def test_service_catalog_search_trims_whitespace_and_ignores_case(monkeypatch):
    rows = [
        {"module_code": "mod_01", "display_name": "Leave Application", "lifecycle_status": "in_development"},
        {"module_code": "mod_10", "display_name": "Loan EMI Calculator", "lifecycle_status": "planned"},
    ]
    monkeypatch.setattr(main, "engine", FakeEngine({"modules": rows, "capabilities": []}))

    payload = main.search_service_catalog("  lOaN  ")

    assert [item["module_code"] for item in payload["results"]] == ["mod_10"]


def test_service_catalog_search_returns_empty_for_whitespace_only(monkeypatch):
    rows = [
        {"module_code": "mod_01", "display_name": "Leave Application", "lifecycle_status": "planned"},
    ]
    monkeypatch.setattr(main, "engine", FakeEngine({"modules": rows, "capabilities": []}))

    assert main.search_service_catalog("   ") == {"results": []}


def test_capability_search_trims_whitespace_and_ignores_case(monkeypatch):
    rows = [
        SimpleNamespace(capability_id=34, display_name="Low-bandwidth Optimisation Engine", lifecycle_status="in_development"),
        SimpleNamespace(capability_id=13, display_name="Search across all services", lifecycle_status="planned"),
    ]
    monkeypatch.setattr(main, "engine", FakeEngine({"modules": [], "capabilities": rows}))

    payload = main.search_shared_capabilities("  LOW-BANDWIDTH ")

    assert [item["capability_id"] for item in payload["results"]] == ["34"]



def test_service_search_endpoint_enforces_query_length_and_returns_matches(monkeypatch):
    rows = [
        {"module_code": "mod_10", "display_name": "Loan EMI Calculator", "lifecycle_status": "in_development"},
    ]
    monkeypatch.setattr(main, "engine", FakeEngine({"modules": rows, "capabilities": []}))

    with TestClient(main.app) as client:
        short = client.get("/api/v1/search", params={"q": "x"})
        long = client.get("/api/v1/search", params={"q": "x" * 101})
        match = client.get("/api/v1/search", params={"q": "LOAN"})

    assert short.status_code == 422
    assert long.status_code == 422
    assert match.status_code == 200
    assert match.json()["results"][0]["module_code"] == "mod_10"


def test_capability_search_endpoint_enforces_query_length(monkeypatch):
    rows = [
        SimpleNamespace(capability_id=34, display_name="Low-bandwidth Optimisation Engine", lifecycle_status="in_development"),
    ]
    monkeypatch.setattr(main, "engine", FakeEngine({"modules": [], "capabilities": rows}))

    with TestClient(main.app) as client:
        short = client.get("/api/v1/search/capabilities", params={"q": "x"})
        long = client.get("/api/v1/search/capabilities", params={"q": "x" * 101})
        match = client.get("/api/v1/search/capabilities", params={"q": "bandwidth"})

    assert short.status_code == 422
    assert long.status_code == 422
    assert match.status_code == 200
    assert match.json()["results"][0]["capability_id"] == "34"

def test_service_search_endpoint_trims_whitespace_before_matching(monkeypatch):
    rows = [
        {"module_code": "mod_10", "display_name": "Loan EMI Calculator", "lifecycle_status": "in_development"},
    ]
    monkeypatch.setattr(main, "engine", FakeEngine({"modules": rows, "capabilities": []}))
    with TestClient(main.app) as client:
        response = client.get("/api/v1/search", params={"q": "  LOAN  "})
        whitespace = client.get("/api/v1/search", params={"q": "   "})
    assert response.status_code == 200
    assert [item["module_code"] for item in response.json()["results"]] == ["mod_10"]
    assert whitespace.status_code == 200
    assert whitespace.json() == {"results": []}


def test_capability_search_endpoint_trims_whitespace_before_matching(monkeypatch):
    rows = [
        SimpleNamespace(capability_id=13, display_name="Search across all services", lifecycle_status="in_development"),
    ]
    monkeypatch.setattr(main, "engine", FakeEngine({"modules": [], "capabilities": rows}))
    with TestClient(main.app) as client:
        response = client.get("/api/v1/search/capabilities", params={"q": "  SEARCH  "})
        whitespace = client.get("/api/v1/search/capabilities", params={"q": "   "})
    assert response.status_code == 200
    assert [item["capability_id"] for item in response.json()["results"]] == ["13"]
    assert whitespace.status_code == 200
    assert whitespace.json() == {"results": []}



def test_shared_capability_list_paginates_in_stable_id_order(monkeypatch):
    rows = [
        SimpleNamespace(capability_id=number, display_name=f"Capability {number}", lifecycle_status="planned")
        for number in (5, 1, 4, 2, 3)
    ]

    class PaginationConnection:
        def execute(self, statement, params=None):
            assert "ORDER BY capability_id" in str(statement)
            assert "LIMIT :page_limit OFFSET :page_offset" in str(statement)
            assert params == {"lifecycle_status": None, "page_limit": 2, "page_offset": 1}
            return FakeResult(rows[1:3])

    class PaginationEngine:
        @contextmanager
        def connect(self):
            yield PaginationConnection()

        def dispose(self):
            return None

    monkeypatch.setattr(main, "engine", PaginationEngine())

    payload = main.list_shared_capabilities(limit=2, offset=1)

    assert [item["capability_id"] for item in payload["capabilities"]] == ["01", "04"]


def test_shared_capability_list_combines_lifecycle_filter_and_pagination(monkeypatch):
    rows = [
        SimpleNamespace(capability_id=7, display_name="Offline mode", lifecycle_status="in_development"),
        SimpleNamespace(capability_id=8, display_name="Voice interface", lifecycle_status="in_development"),
    ]

    class FilteredPaginationConnection:
        def execute(self, statement, params=None):
            assert "lifecycle_status = CAST(:lifecycle_status AS text)" in str(statement)
            assert params == {
                "lifecycle_status": "in_development",
                "page_limit": 1,
                "page_offset": 1,
            }
            return FakeResult(rows[1:])

    class FilteredPaginationEngine:
        @contextmanager
        def connect(self):
            yield FilteredPaginationConnection()

        def dispose(self):
            return None

    monkeypatch.setattr(main, "engine", FilteredPaginationEngine())

    payload = main.list_shared_capabilities(
        lifecycle_status="in_development",
        limit=1,
        offset=1,
    )

    assert payload["capabilities"] == [{
        "capability_id": "08",
        "display_name": "Voice interface",
        "lifecycle_status": "in_development",
    }]


def test_shared_capability_list_endpoint_rejects_invalid_pagination(monkeypatch):
    monkeypatch.setattr(main, "engine", FakeEngine({"modules": [], "capabilities": []}))

    with TestClient(main.app) as client:
        zero_limit = client.get("/api/v1/capabilities", params={"limit": 0})
        oversized_limit = client.get("/api/v1/capabilities", params={"limit": 39})
        negative_offset = client.get("/api/v1/capabilities", params={"offset": -1})
        excessive_offset = client.get("/api/v1/capabilities", params={"offset": 1001})

    assert zero_limit.status_code == 422
    assert oversized_limit.status_code == 422
    assert negative_offset.status_code == 422
    assert excessive_offset.status_code == 422


def test_service_catalog_search_supports_bounded_pagination(monkeypatch):
    rows = [
        {"module_code": f"mod_{number:03d}", "display_name": f"Common service {number}", "lifecycle_status": "planned"}
        for number in range(1, 6)
    ]
    monkeypatch.setattr(main, "engine", FakeEngine({"modules": rows, "capabilities": []}))

    payload = main.search_service_catalog("common", limit=2, offset=2)

    assert [item["module_code"] for item in payload["results"]] == ["mod_003", "mod_004"]


def test_service_catalog_search_endpoint_paginates_and_rejects_out_of_range(monkeypatch):
    rows = [
        {"module_code": f"mod_{number:03d}", "display_name": f"Common service {number}", "lifecycle_status": "planned"}
        for number in range(1, 6)
    ]
    monkeypatch.setattr(main, "engine", FakeEngine({"modules": rows, "capabilities": []}))

    with TestClient(main.app) as client:
        page = client.get("/api/v1/search", params={"q": "common", "limit": 2, "offset": 1})
        invalid_low = client.get("/api/v1/search", params={"q": "common", "limit": 0})
        invalid_high = client.get("/api/v1/search", params={"q": "common", "limit": 103})
        invalid_offset = client.get("/api/v1/search", params={"q": "common", "offset": 1001})

    assert page.status_code == 200
    assert [item["module_code"] for item in page.json()["results"]] == ["mod_002", "mod_003"]
    assert invalid_low.status_code == 422
    assert invalid_high.status_code == 422
    assert invalid_offset.status_code == 422


def test_catalogue_search_endpoints_reject_control_characters(monkeypatch):
    monkeypatch.setattr(main, "engine", FakeEngine({"modules": [], "capabilities": []}))
    with TestClient(main.app) as client:
        module_response = client.get("/api/v1/search", params={"q": "ab\x00cd"})
        capability_response = client.get("/api/v1/search/capabilities", params={"q": "ab\x7fcd"})
    assert module_response.status_code == 422
    assert capability_response.status_code == 422
    assert "ab" not in module_response.text
    assert "ab" not in capability_response.text



def test_service_catalog_search_caps_results_to_registered_module_limit(monkeypatch):
    rows = [
        {"module_code": f"mod_{number:03d}", "display_name": f"Common service {number}", "lifecycle_status": "planned"}
        for number in range(1, 111)
    ]
    monkeypatch.setattr(main, "engine", FakeEngine({"modules": rows, "capabilities": []}))

    payload = main.search_service_catalog("common")

    assert len(payload["results"]) == 102
    assert payload["results"][0]["module_code"] == "mod_001"
    assert payload["results"][-1]["module_code"] == "mod_102"


def test_capability_search_caps_results_to_registered_capability_limit(monkeypatch):
    rows = [
        SimpleNamespace(capability_id=number, display_name=f"Common capability {number}", lifecycle_status="planned")
        for number in range(1, 45)
    ]
    monkeypatch.setattr(main, "engine", FakeEngine({"modules": [], "capabilities": rows}))

    payload = main.search_shared_capabilities("common")

    assert len(payload["results"]) == 38
    assert payload["results"][0]["capability_id"] == "01"
    assert payload["results"][-1]["capability_id"] == "38"



def test_capability_search_supports_bounded_pagination(monkeypatch):
    rows = [
        SimpleNamespace(capability_id=number, display_name=f"Common capability {number}", lifecycle_status="planned")
        for number in range(1, 6)
    ]
    monkeypatch.setattr(main, "engine", FakeEngine({"modules": [], "capabilities": rows}))

    payload = main.search_shared_capabilities("common", limit=2, offset=2)

    assert [item["capability_id"] for item in payload["results"]] == ["03", "04"]


def test_capability_search_endpoint_paginates_and_rejects_out_of_range(monkeypatch):
    rows = [
        SimpleNamespace(capability_id=number, display_name=f"Common capability {number}", lifecycle_status="planned")
        for number in range(1, 6)
    ]
    monkeypatch.setattr(main, "engine", FakeEngine({"modules": [], "capabilities": rows}))

    with TestClient(main.app) as client:
        page = client.get("/api/v1/search/capabilities", params={"q": "common", "limit": 2, "offset": 1})
        invalid_limit_low = client.get("/api/v1/search/capabilities", params={"q": "common", "limit": 0})
        invalid_limit_high = client.get("/api/v1/search/capabilities", params={"q": "common", "limit": 39})
        invalid_offset = client.get("/api/v1/search/capabilities", params={"q": "common", "offset": 1001})

    assert page.status_code == 200
    assert [item["capability_id"] for item in page.json()["results"]] == ["02", "03"]
    assert invalid_limit_low.status_code == 422
    assert invalid_limit_high.status_code == 422
    assert invalid_offset.status_code == 422


def test_catalogue_search_endpoints_reject_c1_unicode_controls(monkeypatch):
    monkeypatch.setattr(main, "engine", FakeEngine({"modules": [], "capabilities": []}))
    with TestClient(main.app) as client:
        module_response = client.get("/api/v1/search", params={"q": "ab\u0085cd"})
        capability_response = client.get("/api/v1/search/capabilities", params={"q": "ab\u009fcd"})
    assert module_response.status_code == 422
    assert capability_response.status_code == 422
    assert "ab" not in module_response.text
    assert "ab" not in capability_response.text


def test_catalogue_search_uses_unicode_canonical_equivalence_and_collapsed_whitespace(monkeypatch):
    rows = [
        {"module_code": "mod_77", "display_name": "Café  Learning", "lifecycle_status": "planned"},
    ]
    monkeypatch.setattr(main, "engine", FakeEngine({"modules": rows, "capabilities": []}))
    # The query uses decomposed e + combining acute; the catalogue stores NFC.
    payload = main.search_service_catalog("  CAFE\u0301   LEARNING  ")
    assert [item["module_code"] for item in payload["results"]] == ["mod_77"]



def test_shared_capability_detail_returns_registered_capability(monkeypatch):
    rows = [
        SimpleNamespace(capability_id=34, display_name="Low-Bandwidth Optimisation Engine", lifecycle_status="in_development"),
    ]
    monkeypatch.setattr(main, "engine", FakeEngine({"modules": [], "capabilities": rows}))

    payload = main.get_shared_capability(34)

    assert payload == {
        "capability_id": "34",
        "display_name": "Low-Bandwidth Optimisation Engine",
        "lifecycle_status": "in_development",
    }


def test_shared_capability_detail_returns_not_found_for_unregistered_id(monkeypatch):
    monkeypatch.setattr(main, "engine", FakeEngine({"modules": [], "capabilities": []}))

    from fastapi import HTTPException
    import pytest

    with pytest.raises(HTTPException) as error:
        main.get_shared_capability(38)

    assert error.value.status_code == 404


def test_shared_capability_detail_endpoint_validates_id_and_returns_payload(monkeypatch):
    rows = [
        SimpleNamespace(capability_id=1, display_name="Multilingual voice assistant", lifecycle_status="planned"),
    ]
    monkeypatch.setattr(main, "engine", FakeEngine({"modules": [], "capabilities": rows}))

    with TestClient(main.app) as client:
        valid = client.get("/api/v1/capabilities/1")
        below_range = client.get("/api/v1/capabilities/0")
        above_range = client.get("/api/v1/capabilities/39")

    assert valid.status_code == 200
    assert valid.json()["capability_id"] == "01"
    assert valid.json()["lifecycle_status"] == "planned"
    assert below_range.status_code == 422
    assert above_range.status_code == 422


def test_shared_capability_summary_reports_lifecycle_counts_without_claiming_verification(monkeypatch):
    row = SimpleNamespace(
        total=38,
        planned=20,
        in_development=9,
        implemented=7,
        deprecated=2,
    )

    class SummaryConnection:
        def execute(self, statement, params=None):
            assert "COUNT(*) FILTER" in str(statement)
            return FakeResult([row])

    class SummaryEngine:
        @contextmanager
        def connect(self):
            yield SummaryConnection()

        def dispose(self):
            return None

    monkeypatch.setattr(main, "engine", SummaryEngine())

    payload = main.get_shared_capability_summary()

    assert payload == {
        "total": 38,
        "planned": 20,
        "in_development": 9,
        "implemented": 7,
        "deprecated": 2,
        "implementation_percent": 18.42,
        "measurement": "catalogue_lifecycle_only",
        "verification_claim": "not_assessed",
    }


def test_shared_capability_summary_endpoint_returns_zero_percent_for_empty_catalogue(monkeypatch):
    row = SimpleNamespace(total=0, planned=0, in_development=0, implemented=0, deprecated=0)

    class SummaryConnection:
        def execute(self, statement, params=None):
            return FakeResult([row])

    class SummaryEngine:
        @contextmanager
        def connect(self):
            yield SummaryConnection()

        def dispose(self):
            return None

    monkeypatch.setattr(main, "engine", SummaryEngine())

    with TestClient(main.app) as client:
        response = client.get("/api/v1/capabilities/summary")

    assert response.status_code == 200
    assert response.json()["implementation_percent"] == 0.0
    assert response.json()["verification_claim"] == "not_assessed"


def test_shared_capability_list_filters_by_valid_lifecycle_status(monkeypatch):
    rows = [
        SimpleNamespace(capability_id=2, display_name="Language interface", lifecycle_status="in_development"),
        SimpleNamespace(capability_id=3, display_name="Offline modes", lifecycle_status="planned"),
        SimpleNamespace(capability_id=4, display_name="AI assistant", lifecycle_status="implemented"),
    ]
    monkeypatch.setattr(main, "engine", FakeEngine({"modules": [], "capabilities": rows}))

    with TestClient(main.app) as client:
        all_items = client.get("/api/v1/capabilities")
        in_development = client.get("/api/v1/capabilities", params={"lifecycle_status": "in_development"})
        invalid = client.get("/api/v1/capabilities", params={"lifecycle_status": "unknown"})

    assert all_items.status_code == 200
    assert len(all_items.json()["capabilities"]) == 3
    assert in_development.status_code == 200
    assert [item["capability_id"] for item in in_development.json()["capabilities"]] == ["02"]
    assert invalid.status_code == 422


def test_module_catalogue_page_returns_stable_last_page_and_continuation_metadata(monkeypatch):
    rows = [
        {"module_code": f"mod_{number:02d}", "display_name": f"Module {number}", "lifecycle_status": "planned"}
        for number in range(1, 103)
    ]
    monkeypatch.setattr(main, "engine", FakeEngine({"modules": rows, "capabilities": []}))

    with TestClient(main.app) as client:
        response = client.get("/api/v1/modules/page", params={"limit": 20, "offset": 100})

    assert response.status_code == 200
    payload = response.json()
    assert [item["module_code"] for item in payload["items"]] == ["mod_101", "mod_102"]
    assert payload["pagination"] == {
        "limit": 20,
        "offset": 100,
        "total": 102,
        "has_more": False,
        "next_offset": None,
    }


def test_module_catalogue_page_rejects_out_of_range_bounds(monkeypatch):
    rows = [
        {"module_code": f"mod_{number:02d}", "display_name": f"Module {number}", "lifecycle_status": "planned"}
        for number in range(1, 103)
    ]
    monkeypatch.setattr(main, "engine", FakeEngine({"modules": rows, "capabilities": []}))

    with TestClient(main.app) as client:
        zero_limit = client.get("/api/v1/modules/page", params={"limit": 0})
        oversized_limit = client.get("/api/v1/modules/page", params={"limit": 101})
        negative_offset = client.get("/api/v1/modules/page", params={"offset": -1})
        excessive_offset = client.get("/api/v1/modules/page", params={"offset": 100001})

    assert zero_limit.status_code == 422
    assert oversized_limit.status_code == 422
    assert negative_offset.status_code == 422
    assert excessive_offset.status_code == 422
