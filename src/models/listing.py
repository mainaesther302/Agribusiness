"""Produce listed for sale by a user."""

from src.extensions import db
from src.models.base import TimestampMixin


class Listing(TimestampMixin, db.Model):
    """A quantity of produce a producer is offering.

    Contact details and the seller's identity belong to ``User``. This table
    only stores the offer itself, which keeps producers' details in one place.
    """

    __tablename__ = "listings"

    id = db.Column(db.Integer, primary_key=True)
    seller_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    product_name = db.Column(db.String(100), nullable=False, index=True)
    description = db.Column(db.Text)
    category = db.Column(db.String(50))
    price = db.Column(db.Numeric(12, 2), nullable=False)
    quantity = db.Column(db.Numeric(12, 2), nullable=False)
    unit = db.Column(db.String(20), nullable=False, default="kg")
    county = db.Column(db.String(60), nullable=False)
    town = db.Column(db.String(60), nullable=False)
    status = db.Column(db.String(20), nullable=False, default="active", index=True)

    seller = db.relationship("User", back_populates="listings")

    @property
    def is_available(self) -> bool:
        return self.status == "active" and self.quantity > 0

    def __repr__(self) -> str:
        return f"Listing('{self.product_name}', {self.quantity}{self.unit})"
