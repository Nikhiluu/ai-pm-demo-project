from collections.abc import Callable


CredentialVerifier = Callable[[str, str], bool]


def login(username: str, password: str, verify_credentials: CredentialVerifier) -> dict:
    if not isinstance(username, str) or not username.strip():
        return {"status_code": 400, "message": "Username is required."}
    if not isinstance(password, str) or not password:
        return {"status_code": 400, "message": "Password is required."}

    try:
        valid_credentials = verify_credentials(username.strip(), password)
    except (TimeoutError, ConnectionError, OSError):
        return {"status_code": 503, "message": "Authentication service is unavailable."}

    if not valid_credentials:
        return {"status_code": 401, "message": "Invalid username or password."}
    return {"status_code": 200, "message": "Login successful."}
