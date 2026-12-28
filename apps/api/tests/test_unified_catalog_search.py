from contextlib import contextmanager
from types import SimpleNamespace
from fastapi.testclient import TestClient
from dainik_sahayak_api import main

class Rows:
    def __init__(self, rows): self.rows = rows
    def __iter__(self):
        return iter([SimpleNamespace(_mapping=row, **row) if isinstance(row, dict) else row for row in self.rows])

class Connection:
    def __init__(self, modules, capabilities): self.modules, self.capabilities = modules, capabilities
    def execute(self, statement, params=None):
        sql = str(statement)
        if "FROM service_module_catalog" in sql: return Rows(self.modules)
        if "FROM shared_capability_catalog" in sql:
            rows = self.capabilities
            status = (params or {}).get("lifecycle_status")
            return Rows([row for row in rows if not status or row.lifecycle_status == status])
        raise AssertionError(sql)

class Engine:
    def __init__(self, modules, capabilities): self.modules, self.capabilities = modules, capabilities
    @contextmanager
    def connect(self): yield Connection(self.modules, self.capabilities)
    def dispose(self): return None

def test_unified_catalogue_search_returns_module_and_capability_results(monkeypatch):
    monkeypatch.setattr(main, "engine", Engine(
        [{"module_code":"mod_10","display_name":"Loan EMI Calculator","lifecycle_status":"planned"}],
        [SimpleNamespace(capability_id=13,display_name="Search across all services",lifecycle_status="implemented")]))
    with TestClient(main.app) as client:
        capability = client.get("/api/v1/catalog/search", params={"q":"search"})
        module = client.get("/api/v1/catalog/search", params={"q":"loan"})
    assert capability.status_code == module.status_code == 200
    assert capability.json()["results"][0]["kind"] == "capability"
    assert capability.json()["results"][0]["id"] == "13"
    assert module.json()["results"][0]["kind"] == "module"

def test_unified_catalogue_search_paginates_in_stable_order(monkeypatch):
    monkeypatch.setattr(main, "engine", Engine(
        [{"module_code":"mod_02","display_name":"Leave Application","lifecycle_status":"planned"},
         {"module_code":"mod_01","display_name":"Leave Letter","lifecycle_status":"planned"}],
        [SimpleNamespace(capability_id=9,display_name="Leave reminders",lifecycle_status="planned")]))
    with TestClient(main.app) as client:
        first = client.get("/api/v1/catalog/search", params={"q":"leave","limit":2})
        second = client.get("/api/v1/catalog/search", params={"q":"leave","limit":2,"offset":2})
    assert [x["id"] for x in first.json()["results"]] == ["mod_01","mod_02"]
    assert first.json()["pagination"]["has_more"] is True
    assert first.json()["pagination"]["next_offset"] == 2
    assert [x["id"] for x in second.json()["results"]] == ["09"]
    assert second.json()["pagination"]["has_more"] is False

def test_unified_catalogue_search_rejects_invalid_input(monkeypatch):
    monkeypatch.setattr(main, "engine", Engine([], []))
    with TestClient(main.app) as client:
        control = client.get("/api/v1/catalog/search", params={"q":"leave\\u202e"})
        bad_limit = client.get("/api/v1/catalog/search", params={"q":"leave","limit":101})
        short = client.get("/api/v1/catalog/search", params={"q":"x"})
    assert control.status_code == bad_limit.status_code == short.status_code == 422
