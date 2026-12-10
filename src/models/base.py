"""Shared model helpers."""

from datetime import datetime, timezone

from src.extensions import db


def utcnow() -> datetime:
    """Timezone-aware UTC timestamp used by model defaults."""
    return datetime.now(timezone.utc)


class TimestampMixin:
    """Adds creation and update timestamps to a model."""

    created_at = db.Column(db.DateTime(timezone=True), default=utcnow, nullable=False)
    updated_at = db.Column(
        db.DateTime(timezone=True), default=utcnow, onupdate=utcnow, nullable=False
    )
