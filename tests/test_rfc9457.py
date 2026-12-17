import pickle
from types import MappingProxyType

import pytest
from multidict import CIMultiDict

import rfc9457 as error


class NotFoundError(error.NotFoundProblem):
    title = "a 404 message"


class InvalidAuthError(error.UnauthorisedProblem):
    title = "a 401 message"


class BadRequestError(error.BadRequestProblem):
    title = "a 400 message"


class ServerExceptionError(error.ServerProblem):
    title = "a 500 message"


@pytest.mark.parametrize(
    ("exc", "type_"),
    [
        (NotFoundError, "not-found"),
        (InvalidAuthError, "invalid-auth"),
        (BadRequestError, "bad-request"),
        (ServerExceptionError, "server-exception"),
    ],
)
def test_marshal(exc, type_):
    e = exc("detail")

    assert e.marshal() == {
        "type": type_,
        "title": e.title,
        "detail": "detail",
        "status": e.status,
    }


@pytest.mark.parametrize("uri", ["", None])
def test_marshal_strict_requires_uri(uri: str):
    e = NotFoundError("detail")

    with pytest.raises(ValueError, match=r"Strict mode requires a uri template."):
        e.marshal(strict=True, uri=uri)


def test_marshal_strict_defaults_type_to_aboutblank():
    e = NotFoundError("detail")

    assert e.marshal(uri="https://my-docs/errors/{status}/{type}", strict=True) == {
        "type": "about:blank",
        "title": e.title,
        "detail": "detail",
        "status": e.status,
    }


def test_marshal_with_uri():
    e = NotFoundError("detail")

    assert e.marshal(uri="https://my-docs/errors/{status}/{type}") == {
        "type": "https://my-docs/errors/404/not-found",
        "title": "a 404 message",
        "detail": "detail",
        "status": 404,
    }


@pytest.mark.parametrize(
    "exc",
    [
        NotFoundError,
        InvalidAuthError,
        BadRequestError,
        ServerExceptionError,
    ],
)
def test_str(exc):
    e = exc("detail")

    assert str(e) == e.title


@pytest.mark.parametrize(
    "exc",
    [
        NotFoundError,
        InvalidAuthError,
        BadRequestError,
        ServerExceptionError,
    ],
)
def test_repr(exc):
    e = exc("detail")

    assert repr(e) == f"{exc.__name__}<title={e.title}; detail=detail>"


@pytest.mark.parametrize(
    "extra",
    [
        " ",
        "type",
        "title",
        "status",
    ],
)
def test_init_with_bad_extras(extra):
    with pytest.raises(ValueError, match=f"Illegal extra keys: {{'{extra}'}}"):
        NotFoundError(**{extra: "value"})  # type: ignore[invalid-argument-type]


@pytest.mark.parametrize("extra", [" ", "type"])
def test_problem_init_with_bad_extras(extra):
    with pytest.raises(ValueError, match=f"Illegal extra keys: {{'{extra}'}}"):
        error.Problem("title", **{extra: "value"})  # type: ignore[invalid-argument-type]


def test_redirect_init_with_bad_extras():
    with pytest.raises(ValueError, match=r"Illegal extra keys: \{'title'\}"):
        error.RedirectProblem("/new", title="value")


class HTTPTimeoutError(Exception): ...


class HTTP2Error(Exception): ...


class ErrorBudgetExceeded(Exception): ...  # noqa: N818 - checks a name without the Error suffix


class ServerErrorHandlerError(Exception): ...


@pytest.mark.parametrize(
    ("exc", "type_"),
    [
        (NotFoundError, "not-found"),
        (error.NotFoundProblem, "not-found-problem"),
        (error.Problem, "problem"),
        (HTTPTimeoutError, "http-timeout"),
        (HTTP2Error, "http2"),
        (ErrorBudgetExceeded, "error-budget-exceeded"),
        (ServerErrorHandlerError, "server-error-handler"),
    ],
)
def test_error_class_to_type(exc, type_):
    assert error.error_class_to_type(exc.__new__(exc)) == type_


def test_marshal_with_extras():
    e = NotFoundError(key1="value1", key2=["value2", "value3"])

    assert e.marshal() == {
        "type": "not-found",
        "title": "a 404 message",
        "status": 404,
        "key1": "value1",
        "key2": ["value2", "value3"],
    }


class HeaderError(error.BadRequestProblem):
    headers_ = CIMultiDict(header1="value1")


def test_pass_in_headers():
    e = NotFoundError(detail="detail", headers=CIMultiDict(header1="value1", header2="value2"))

    assert e.headers == {"header1": "value1", "header2": "value2"}


def test_builtin_headers():
    e = HeaderError(detail="detail")

    assert e.headers == {"header1": "value1"}


def test_augment_headers():
    e = HeaderError(detail="detail", headers=CIMultiDict(header2="value2"))

    assert e.headers == {"header1": "value1", "header2": "value2"}


def test_replace_headers():
    e = HeaderError(detail="detail", headers=CIMultiDict(header1="value2"))

    assert e.headers == {"header1": "value2"}


def test_redirect_location():
    class CustomRedirect(error.RedirectProblem):
        title = "Moved"

    e = CustomRedirect("new-location", "detail")

    assert e.headers == CIMultiDict(Location="new-location")


def test_redirect_location_headers_override():
    class CustomRedirect(error.RedirectProblem):
        title = "Moved"

    e = CustomRedirect("new-location", "detail", headers=CIMultiDict(location="my-location"))

    assert e.headers == CIMultiDict(location="my-location")


def test_marshal_uri_leaves_unknown_placeholders():
    e = NotFoundError("detail")

    assert e.marshal(uri="https://my-docs/errors/{code}/{type}")["type"] == "https://my-docs/errors/{code}/not-found"


def test_marshal_uri_with_extras():
    e = NotFoundError("detail", code="E123")

    assert e.marshal(uri="https://my-docs/errors/{code}")["type"] == "https://my-docs/errors/E123"


def test_status_code_follows_status():
    gone = 410
    e = NotFoundError("detail")
    e.status = gone

    assert e.status_code == gone


@pytest.mark.parametrize(
    "exc",
    [
        error.Problem("title", type_="custom", detail="detail", status=418, headers={"h": "v"}, code="E1"),
        error.Problem(title="title", detail="detail"),
        NotFoundError(detail="detail", code="E1"),
        HeaderError(detail="detail", headers=CIMultiDict(header2="value2")),
        error.RedirectProblem(location="/new", detail="detail"),
        error.RedirectProblem("/new", "detail"),
    ],
)
def test_pickle_round_trip(exc):
    loaded = pickle.loads(pickle.dumps(exc))  # noqa: S301

    assert type(loaded) is type(exc)
    assert loaded.args == exc.args
    assert loaded.__dict__ == exc.__dict__
    assert loaded.marshal() == exc.marshal()


class ReadOnlyHeaderError(error.BadRequestProblem):
    headers_ = MappingProxyType({"Header1": "value1"})


def test_class_headers_accept_read_only_mapping():
    e = ReadOnlyHeaderError(detail="detail", headers={"header1": "value2"})

    assert e.headers == CIMultiDict(header1="value2")


def test_problem_accepts_mapping_headers():
    e = error.Problem("title", headers={"header1": "value1"})

    assert e.headers == {"header1": "value1"}
