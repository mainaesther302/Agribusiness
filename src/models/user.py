"""User account and authentication model."""

from flask import current_app
from flask_login import UserMixin
from itsdangerous import BadSignature, SignatureExpired, URLSafeTimedSerializer

from src.extensions import bcrypt, db
from src.models.base import TimestampMixin

RESET_SALT = "password-reset"


class User(UserMixin, TimestampMixin, db.Model):
    """A person using the marketplace.

    One account can both sell produce and post purchase requests, so there is
    no fixed buyer/seller role. Contact details live here and are reused by the
    user's listings instead of being copied onto every record.
    """

    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False, index=True)
    email = db.Column(db.String(255), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)

    full_name = db.Column(db.String(80))
    phone_number = db.Column(db.String(20))
    county = db.Column(db.String(60))
    town = db.Column(db.String(60))

    listings = db.relationship(
        "Listing",
        back_populates="seller",
        cascade="all, delete-orphan",
        lazy="select",
    )
    purchase_requests = db.relationship(
        "PurchaseRequest",
        back_populates="buyer",
        cascade="all, delete-orphan",
        lazy="select",
    )

    def set_password(self, password: str) -> None:
        """Hash and store a new password."""
        self.password_hash = bcrypt.generate_password_hash(password).decode("utf-8")

    def check_password(self, password: str) -> bool:
        """Safely compare a plain password with the stored hash."""
        if not self.password_hash:
            return False

        stored = self.password_hash
        if isinstance(stored, bytes):
            stored = stored.decode("utf-8")

        try:
            return bcrypt.check_password_hash(stored, password)
        except (ValueError, TypeError):
            return False

    def get_reset_token(self, expires_sec: int = 1800) -> str:
        """Create a signed, time-limited password reset token."""
        serializer = URLSafeTimedSerializer(
            current_app.config["SECRET_KEY"], salt=RESET_SALT
        )
        return serializer.dumps({"user_id": self.id})

    @staticmethod
    def verify_reset_token(token: str, expires_sec: int = 1800):
        """Return the user for a valid token, otherwise ``None``."""
        serializer = URLSafeTimedSerializer(
            current_app.config["SECRET_KEY"], salt=RESET_SALT
        )
        try:
            data = serializer.loads(token, max_age=expires_sec)
        except (BadSignature, SignatureExpired):
            return None

        user_id = data.get("user_id")
        return db.session.get(User, user_id) if user_id else None

    @property
    def display_name(self) -> str:
        return self.full_name or self.username

    def __repr__(self) -> str:
        return f"User('{self.username}', '{self.email}')"
