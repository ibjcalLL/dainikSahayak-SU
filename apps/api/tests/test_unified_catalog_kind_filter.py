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
        if "FROM shared_capability_catalog" in sql: return Rows(self.capabilities)
        raise AssertionError(sql)
class Engine:
    def __init__(self, modules, capabilities): self.modules, self.capabilities = modules, capabilities
    @contextmanager
    def connect(self): yield Connection(self.modules, self.capabilities)
    def dispose(self): return None

def test_unified_search_can_limit_results_to_one_catalogue_kind(monkeypatch):
    monkeypatch.setattr(main, "engine", Engine(
        [{"module_code":"mod_10","display_name":"Loan EMI","lifecycle_status":"planned"}],
        [SimpleNamespace(capability_id=11,display_name="Loan payments","lifecycle_status":"planned")]))
    with TestClient(main.app) as client:
        modules = client.get("/api/v1/catalog/search", params={"q":"loan","kind":"module"})
        capabilities = client.get("/api/v1/catalog/search", params={"q":"loan","kind":"capability"})
        invalid = client.get("/api/v1/catalog/search", params={"q":"loan","kind":"other"})
    assert [x["kind"] for x in modules.json()["results"]] == ["module"]
    assert [x["kind"] for x in capabilities.json()["results"]] == ["capability"]
    assert invalid.status_code == 422
