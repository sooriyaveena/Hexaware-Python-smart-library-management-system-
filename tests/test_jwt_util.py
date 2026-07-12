from util.jwt_util import (
    generate_token,
    verify_token,
    decode_token
)


def test_generate_and_verify_token():
    token = generate_token(
        1,
        "admin1",
        "admin"
    )

    assert token is not None
    assert verify_token(token) is True


def test_decode_token():
    token = generate_token(
        1,
        "admin1",
        "admin"
    )

    payload = decode_token(token)

    assert payload["user_id"] == 1
    assert payload["username"] == "admin1"
    assert payload["role"] == "admin"