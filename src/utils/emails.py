"""Outgoing email helpers.

Email failures are logged and reported to the caller instead of leaking a 500
back to the user, which keeps forms usable when mail is misconfigured.
"""

from flask import current_app, url_for
from flask_mail import Message

from src.extensions import mail


def _send(message: Message) -> bool:
    try:
        mail.send(message)
        return True
    except Exception:
        current_app.logger.exception("Unable to send email to %s", message.recipients)
        return False


def send_password_reset_email(user) -> bool:
    """Send the password reset link for ``user``."""
    token = user.get_reset_token()
    reset_url = url_for("auth.reset_token", token=token, _external=True)

    if current_app.config.get("MAIL_SUPPRESS_SEND"):
        current_app.logger.info("Password reset link for %s: %s", user.email, reset_url)
        return True

    message = Message(
        "Reset your MacaFarm password",
        recipients=[user.email],
    )
    message.body = (
        f"Hi {user.display_name},\n\n"
        "Use the link below to choose a new password. It expires in 30 minutes.\n\n"
        f"{reset_url}\n\n"
        "If you did not request this, you can ignore this email."
    )
    return _send(message)


def send_contact_message(name: str, email: str, body: str) -> bool:
    """Forward a contact form submission to the configured inbox."""
    recipient = (
        current_app.config.get("MAIL_USERNAME")
        or current_app.config.get("MAIL_DEFAULT_SENDER")
    )
    message = Message(
        f"Contact form: {name}",
        recipients=[recipient],
        reply_to=email,
    )
    message.body = f"From: {name} <{email}>\n\n{body}"
    return _send(message)
