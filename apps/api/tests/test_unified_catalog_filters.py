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
            return Rows(self.capabilities)
        raise AssertionError(sql)

class Engine:
    def __init__(self, modules, capabilities): self.modules, self.capabilities = modules, capabilities
    @contextmanager
    def connect(self): yield Connection(self.modules, self.capabilities)
    def dispose(self): return None

def test_unified_search_filters_both_catalogue_types_by_lifecycle(monkeypatch):
    monkeypatch.setattr(main, "engine", Engine(
        [{"module_code":"mod_01","display_name":"Leave Application","lifecycle_status":"planned"},
         {"module_code":"mod_02","display_name":"Leave Reminder","lifecycle_status":"implemented"}],
        [SimpleNamespace(capability_id=9,display_name="Leave notifications",lifecycle_status="implemented"),
         SimpleNamespace(capability_id=10,display_name="Leave export",lifecycle_status="planned")]))
    with TestClient(main.app) as client:
        planned = client.get("/api/v1/catalog/search", params={"q":"leave","lifecycle_status":"planned"})
        implemented = client.get("/api/v1/catalog/search", params={"q":"leave","lifecycle_status":"implemented"})
        invalid = client.get("/api/v1/catalog/search", params={"q":"leave","lifecycle_status":"unknown"})
    assert [(x["kind"],x["id"]) for x in planned.json()["results"]] == [("module","mod_01"),("capability","10")]
    assert [(x["kind"],x["id"]) for x in implemented.json()["results"]] == [("module","mod_02"),("capability","09")]
    assert invalid.status_code == 422
