"""Implement RFC9457 compatible exceptions.

https://www.rfc-editor.org/rfc/rfc9457.html
"""

from __future__ import annotations

import re
import typing as t

from multidict import CIMultiDict

if t.TYPE_CHECKING:
    from collections.abc import Mapping

# Split before a capital that follows a lowercase letter or digit, and before the last capital of an acronym.
CONVERT_RE = re.compile(r"(?<=[a-z0-9])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])")
_RESERVED_EXTRAS = frozenset({"type", "title", "status", "detail"})


class _TemplateValues(dict[str, t.Any]):
    """Leave unknown placeholders in a uri template untouched."""

    def __missing__(self, key: str) -> str:
        return f"{{{key}}}"


def error_class_to_type(exc: Exception) -> str:
    """Convert an exception class name to a `problem-type` string.

    A trailing `Error` is dropped, and acronyms are kept together: `HTTPTimeoutError` becomes `http-timeout`.
    """
    type_ = exc.__class__.__name__.removesuffix("Error")
    return CONVERT_RE.sub("-", type_).lower()


def _validate_extras(extras: Mapping[str, t.Any]) -> None:
    bad_extras = {k for k in extras if k in _RESERVED_EXTRAS or not k.strip()}
    if bad_extras:
        msg = f"Illegal extra keys: {bad_extras}"
        raise ValueError(msg)


class Problem(Exception):  # noqa: N818
    """
    A base exception designed to support all API error handling.
    All exceptions should inherit from this or a subclass of it (depending on the usage),
    this will allow all apps and libraries to maintain a common exception chain.
    """

    def __init__(
        self,
        title: str,
        type_: str | None = None,
        detail: str | None = None,
        status: int = 500,
        headers: Mapping[str, str] | None = None,
        **kwargs: t.Any,
    ) -> None:
        _validate_extras(kwargs)
        self._type = type_
        self.title = title
        self.detail = detail
        self.status = status
        self.headers = headers
        self.extras = kwargs

    def __reduce__(self) -> tuple[t.Any, ...]:
        # Rebuild from instance state rather than `args`, which only holds positional arguments.
        return (self.__class__.__new__, (self.__class__, *self.args), self.__dict__)

    def __str__(self) -> str:
        return self.title

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}<title={self.title}; detail={self.detail}>"

    @property
    def status_code(self) -> int:
        """Alias of `status`, for sentry integrations that expect a status_code attribute."""
        return self.status

    @property
    def type(self) -> str:
        return self._type or error_class_to_type(self)

    def marshal(
        self,
        *,
        uri: str = "",
        strict: bool = False,
    ) -> dict[str, t.Any]:
        """Generate a JSON compatible representation.

        Provide a uri template to expand internal parameters into a full type uri
        Example: "https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/{status}"

        Args:
        ----
            uri: URI / URI template to use as the type; will substitute '{status}', '{title}', '{type}', and **extras.
                Placeholders with no matching value are left untouched.
            strict: If true, enforce type as a uri, and treat unset types as 'about:blank'.
        """
        if strict and not uri:
            msg = "Strict mode requires a uri template."
            raise ValueError(msg)

        # Default to type as uri if not strict, and not supplied
        uri = uri or "{type}"

        type_ = uri.format_map(
            _TemplateValues(self.extras, status=self.status, type=self.type, title=self.title),
        )

        if strict and not self._type:
            type_ = "about:blank"

        optional = self.extras.copy()
        if self.detail:
            optional["detail"] = self.detail

        return {
            "type": type_,
            "title": self.title,
            "status": self.status,
            **optional,
        }


class StatusProblem(Problem):
    type_: str | None = None
    title: str = "Base http exception."
    status: int = 500
    headers_: Mapping[str, str] | None = None

    def __init__(
        self,
        detail: str | None = None,
        headers: Mapping[str, str] | None = None,
        **kwargs: t.Any,
    ) -> None:
        # Check here too: reserved names clash with the arguments passed to Problem and would raise TypeError.
        _validate_extras(kwargs)
        headers_ = CIMultiDict(self.headers_ or {})
        if headers:
            headers_.update(headers)

        super().__init__(
            self.title,
            type_=self.type_,
            detail=detail,
            status=self.status,
            headers=headers_ or None,
            **kwargs,
        )


class ServerProblem(StatusProblem): ...


class RedirectProblem(StatusProblem):
    status = 301

    def __init__(
        self,
        location: str,
        detail: str | None = None,
        headers: Mapping[str, str] | None = None,
        **kwargs: t.Any,
    ) -> None:
        headers_ = CIMultiDict(Location=location)
        headers_.update(headers or CIMultiDict())
        super().__init__(detail=detail, headers=headers_, **kwargs)


class BadRequestProblem(StatusProblem):
    status = 400


class UnauthorisedProblem(StatusProblem):
    status = 401


class ForbiddenProblem(StatusProblem):
    status = 403


class NotFoundProblem(StatusProblem):
    status = 404


class ConflictProblem(StatusProblem):
    status = 409


class UnprocessableProblem(StatusProblem):
    status = 422
