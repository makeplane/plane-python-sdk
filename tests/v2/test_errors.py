import copy
import pickle

import pytest

from plane.api.v2 import PlaneAPIError


def test_from_payload_tolerates_malformed_errors_entries() -> None:
    """`from_payload` must drop a malformed `errors` entry rather than raising, keeping well-formed
    entries and the real HTTP status."""
    error = PlaneAPIError.from_payload(
        400,
        {
            "type": "invalid_request",
            "code": "invalid_request",
            "detail": "bad request",
            "errors": ["oops", {"field": "name", "message": "required"}],
        },
    )

    assert error.status == 400
    assert error.code == "invalid_request"
    assert error.errors is not None
    assert len(error.errors) == 1
    assert error.errors[0].field == "name"


def test_from_payload_all_errors_entries_malformed_leaves_errors_none() -> None:
    error = PlaneAPIError.from_payload(
        400,
        {
            "type": "invalid_request",
            "code": "invalid_request",
            "detail": "bad request",
            "errors": ["oops", "still not a field error"],
        },
    )

    assert error.status == 400
    assert error.errors is None


def test_from_payload_non_dict_body_still_carries_status() -> None:
    error = PlaneAPIError.from_payload(502, "Bad Gateway")

    assert error.status == 502
    assert error.code == "server_error"


def test_the_message_carries_the_field_messages() -> None:
    err = PlaneAPIError.from_payload(
        400,
        {
            "code": "invalid_request",
            "detail": "One or more fields failed validation.",
            "errors": [{"field": "role", "code": "invalid", "message": "Guests stay guests."}],
        },
    )

    assert str(err) == (
        "HTTP 400 invalid_request: One or more fields failed validation. "
        "(role: Guests stay guests.)"
    )


def test_the_message_without_field_errors_is_unchanged() -> None:
    err = PlaneAPIError.from_payload(404, {"code": "not_found", "detail": "Not found."})

    assert str(err) == "HTTP 404 not_found: Not found."


@pytest.mark.parametrize(
    "clone", [lambda e: pickle.loads(pickle.dumps(e)), copy.copy, copy.deepcopy]
)
def test_plane_api_error_survives_pickling_and_copying(clone) -> None:
    """A worker process hands its exception back by pickling it."""
    err = PlaneAPIError.from_payload(
        400,
        {
            "type": "invalid_request",
            "code": "invalid_request",
            "detail": "One or more fields failed validation.",
            "title": "Bad Request",
            "errors": [{"field": "name", "message": "required"}],
        },
    )

    copied = clone(err)

    assert type(copied) is PlaneAPIError
    assert str(copied) == str(err)
    assert vars(copied) == vars(err)


def test_a_deep_copy_of_plane_api_error_shares_nothing_and_keeps_added_attributes() -> None:
    err = PlaneAPIError.from_payload(
        400, {"detail": "bad", "errors": [{"field": "name", "message": "required"}]}
    )
    err.request_id = "abc"

    copied = copy.deepcopy(err)
    copied.errors[0].message = "changed"
    copied.response["detail"] = "changed"

    assert err.errors[0].message == "required"
    assert err.response["detail"] == "bad"
    assert copied.request_id == "abc"
