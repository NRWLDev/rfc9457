from __future__ import annotations

import typing as t

from rfc9457 import Problem


def problem_response(
    description: str,
    examples: list[dict[str, t.Any]],
    component: str = "Problem",
) -> dict[str, t.Any]:
    """Generate an openapi response definition for a problem.

    `examples` should be in the form of marshalled problems.
    """
    if not examples:
        msg = "At least one example is required."
        raise ValueError(msg)

    examples_: dict[str, dict[str, t.Any]] = {}
    for ex in examples:
        key = ex["title"]
        n = 1
        while key in examples_:
            n += 1
            key = f"{ex['title']} ({n})"
        examples_[key] = {"value": ex}

    media_type: dict[str, t.Any] = {
        "schema": {
            "$ref": f"#/components/schemas/{component}",
        },
    }
    if len(examples) > 1:
        media_type["examples"] = examples_
    else:
        media_type["example"] = examples[0]

    return {
        "description": description,
        "content": {
            "application/problem+json": media_type,
        },
    }


def generic_error_responses(*, uri: str = "", strict: bool = False) -> dict[str, dict[str, t.Any]]:
    """Generate generic `4XX` and `5XX` openapi response definitions.

    Args:
        uri: URI / URI template used to marshal the example problems, see `Problem.marshal`.
        strict: Marshal the example problems in strict mode, see `Problem.marshal`.
    """
    client_error = Problem(
        "User facing error message.",
        type_="client-error-type",
        status=400,
        detail="Additional error context.",
    )
    server_error = Problem(
        "User facing error message.",
        type_="server-error-type",
        status=500,
        detail="Additional error context.",
    )
    return {
        "4XX": problem_response(
            description="Client Error",
            examples=[client_error.marshal(uri=uri, strict=strict)],
        ),
        "5XX": problem_response(
            description="Server Error",
            examples=[server_error.marshal(uri=uri, strict=strict)],
        ),
    }


def problem_component(
    title: str,
    required: list[str] | None = None,
    **kwargs: dict[str, t.Any],
) -> dict[str, t.Any]:
    """Generate an openapi component definition for a problem."""
    required = required or []
    extras = kwargs or {
        "detail": {
            "anyOf": [
                {
                    "type": "string",
                },
                {
                    "type": "null",
                },
            ],
            "title": "Problem detail",
        },
    }

    return {
        "properties": {
            "title": {
                "type": "string",
                "title": "Problem title",
            },
            "type": {
                "type": "string",
                "title": "Problem type",
            },
            "status": {
                "type": "integer",
                "title": "Status code",
            },
            **extras,
        },
        "type": "object",
        "required": [
            "type",
            "title",
            "status",
            *required,
        ],
        "title": title,
    }
