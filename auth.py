from collections.abc import Callable
from dataclasses import dataclass


CredentialVerifier = Callable[[str, str], bool]


@dataclass(frozen=True)
class AuthenticationResult:
    authenticated: bool
    message: str
    status_code: int


def authenticate_user(
    username: str | None,
    password: str | None,
    verify_credentials: CredentialVerifier,
) -> AuthenticationResult:
    if not isinstance(username, str) or not username.strip():
        return AuthenticationResult(False, "Username is required.", 400)
    if not isinstance(password, str) or not password:
        return AuthenticationResult(False, "Password is required.", 400)

    try:
        authenticated = verify_credentials(username.strip(), password)
    except (TimeoutError, ConnectionError, OSError):
        return AuthenticationResult(False, "Authentication service is unavailable.", 503)

    if not authenticated:
        return AuthenticationResult(False, "Invalid username or password.", 401)
    return AuthenticationResult(True, "Authentication successful.", 200)
