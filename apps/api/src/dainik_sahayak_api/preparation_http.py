"""Shared HTTP adapter for bounded module preparation previews."""
from collections.abc import Callable
from typing import Any

from fastapi import HTTPException
from pydantic import BaseModel


def make_preparation_handler(
    module: str,
    prepare: Callable[[str, Any], dict[str, Any]],
    payload_model: type[BaseModel],
) -> Callable[[Any], dict[str, Any]]:
    """Translate validation failures into a consistent client-safe 422 response."""
    def endpoint(payload: Any) -> dict[str, Any]:
        try:
            return prepare(module, payload)
        except ValueError as error:
            raise HTTPException(status_code=422, detail=str(error)) from error

    # FastAPI inspects the callable's signature to decide whether a parameter
    # comes from the request body or query string. Preserve the module-specific
    # Pydantic model when building this shared handler dynamically.
    endpoint.__annotations__["payload"] = payload_model
    endpoint.__name__ = f"prepare_{module}"
    return endpoint
