from __future__ import annotations

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient


@pytest.fixture
def client(request: pytest.FixtureRequest) -> TestClient:
    """Build a test client for the router imported by the requesting module."""
    router = getattr(request.module, "router", None)
    if router is None:
        raise RuntimeError(f"{request.module.__name__} must expose a module-level router")
    app = FastAPI()
    app.include_router(router)
    return TestClient(app)
