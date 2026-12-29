"""Shared HTTP adapter for bounded module preparation previews."""
from collections.abc import Callable
from typing import Any

from fastapi import HTTPException


def make_preparation_handler(
    module: str,
    prepare: Callable[[str, Any], dict[str, Any]],
) -> Callable[[Any], dict[str, Any]]:
    """Translate validation failures into a consistent client-safe 422 response."""
    def endpoint(payload: Any) -> dict[str, Any]:
        try:
            return prepare(module, payload)
        except ValueError as error:
            raise HTTPException(status_code=422, detail=str(error)) from error

    endpoint.__name__ = f"prepare_{module}"
    return endpoint
