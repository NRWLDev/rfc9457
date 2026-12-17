import pytest

from rfc9457 import BadRequestProblem, NotFoundProblem, Problem
from rfc9457.openapi import generic_error_responses, problem_component, problem_response


def test_problem_response():
    assert problem_response(
        description="Client Error",
        examples=[
            Problem(
                title="User facing error message.",
                type_="client-error-type",
                status=400,
                detail="Additional error context.",
            ).marshal(),
        ],
    ) == {
        "content": {
            "application/problem+json": {
                "schema": {
                    "$ref": "#/components/schemas/Problem",
                },
                "example": {
                    "title": "User facing error message.",
                    "detail": "Additional error context.",
                    "type": "client-error-type",
                    "status": 400,
                },
            },
        },
        "description": "Client Error",
    }


def test_problem_response_multiple_examples():
    assert problem_response(
        description="Client Error",
        examples=[
            Problem(
                title="User facing error message.",
                type_="client-error-type",
                status=400,
                detail="Additional error context.",
            ).marshal(),
            Problem(
                title="Another user facing error message.",
                type_="another-client-error-type",
                status=400,
                detail="Additional error context.",
            ).marshal(),
        ],
    ) == {
        "content": {
            "application/problem+json": {
                "schema": {
                    "$ref": "#/components/schemas/Problem",
                },
                "examples": {
                    "User facing error message.": {
                        "value": {
                            "title": "User facing error message.",
                            "detail": "Additional error context.",
                            "type": "client-error-type",
                            "status": 400,
                        },
                    },
                    "Another user facing error message.": {
                        "value": {
                            "title": "Another user facing error message.",
                            "detail": "Additional error context.",
                            "type": "another-client-error-type",
                            "status": 400,
                        },
                    },
                },
            },
        },
        "description": "Client Error",
    }


def test_problem_component():
    assert problem_component("Problem") == {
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
        },
        "type": "object",
        "required": [
            "type",
            "title",
            "status",
        ],
        "title": "Problem",
    }


def test_custom_problem_component():
    assert problem_component(
        "RequestValidationError",
        required=["errors"],
        errors={
            "type": "array",
            "items": {
                "$ref": "#/components/schemas/ValidationError",
            },
        },
    ) == {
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
            "errors": {
                "type": "array",
                "items": {
                    "$ref": "#/components/schemas/ValidationError",
                },
            },
        },
        "type": "object",
        "required": [
            "type",
            "title",
            "status",
            "errors",
        ],
        "title": "RequestValidationError",
    }


def test_problem_response_requires_examples():
    with pytest.raises(ValueError, match=r"At least one example is required."):
        problem_response(description="Client Error", examples=[])


def test_problem_response_duplicate_titles():
    examples = [
        NotFoundProblem("first").marshal(),
        NotFoundProblem("second").marshal(),
        BadRequestProblem("third").marshal(),
    ]

    response = problem_response(description="Client Error", examples=examples)

    assert response["content"]["application/problem+json"]["examples"] == {
        "Base http exception.": {"value": examples[0]},
        "Base http exception. (2)": {"value": examples[1]},
        "Base http exception. (3)": {"value": examples[2]},
    }


def _generic_response(description, type_):
    return {
        "description": description,
        "content": {
            "application/problem+json": {
                "schema": {
                    "$ref": "#/components/schemas/Problem",
                },
                "example": {
                    "type": type_,
                    "title": "User facing error message.",
                    "status": 400 if description == "Client Error" else 500,
                    "detail": "Additional error context.",
                },
            },
        },
    }


def test_generic_error_responses():
    assert generic_error_responses() == {
        "4XX": _generic_response("Client Error", "client-error-type"),
        "5XX": _generic_response("Server Error", "server-error-type"),
    }


def test_generic_error_responses_with_uri():
    assert generic_error_responses(uri="https://docs/errors/{type}", strict=True) == {
        "4XX": _generic_response("Client Error", "https://docs/errors/client-error-type"),
        "5XX": _generic_response("Server Error", "https://docs/errors/server-error-type"),
    }


def test_generic_error_responses_strict_requires_uri():
    with pytest.raises(ValueError, match=r"Strict mode requires a uri template."):
        generic_error_responses(strict=True)
