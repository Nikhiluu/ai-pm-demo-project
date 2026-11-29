from collections.abc import Callable
from dataclasses import dataclass


NotificationSender = Callable[[str, str], bool]


@dataclass(frozen=True)
class NotificationResult:
    recipient: str
    message: str
    status: str
    error: str | None = None


def send_notification(
    recipient: str,
    message: str,
    sender: NotificationSender,
) -> NotificationResult:
    if not isinstance(recipient, str) or not recipient.strip():
        return NotificationResult(recipient="", message=message, status="failed", error="Recipient is required.")
    if not isinstance(message, str) or not message.strip():
        return NotificationResult(recipient=recipient.strip(), message="", status="failed", error="Message is required.")

    try:
        sent = sender(recipient.strip(), message.strip())
    except (TimeoutError, ConnectionError, OSError):
        return NotificationResult(
            recipient=recipient.strip(),
            message=message.strip(),
            status="failed",
            error="Notification service is unavailable.",
        )

    return NotificationResult(
        recipient=recipient.strip(),
        message=message.strip(),
        status="sent" if sent else "failed",
        error=None if sent else "Notification service rejected the message.",
    )
