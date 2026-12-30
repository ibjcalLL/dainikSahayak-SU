"""Shared HTTP adapter for bounded module preparation previews."""
import inspect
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

    # FastAPI inspects the callable signature to decide whether a parameter
    # comes from the request body or query string. Updating only __annotations__
    # is insufficient: the original function signature still declares Any,
    # which FastAPI treats as a query parameter. Publish a concrete signature
    # containing the module-specific Pydantic model.
    endpoint.__signature__ = inspect.Signature(
        parameters=[
            inspect.Parameter(
                "payload",
                kind=inspect.Parameter.POSITIONAL_OR_KEYWORD,
                annotation=payload_model,
            )
        ],
        return_annotation=dict[str, Any],
    )
    endpoint.__name__ = f"prepare_{module}"
    return endpoint
