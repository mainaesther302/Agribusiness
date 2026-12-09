"""A buyer's request for produce."""

from src.extensions import db
from src.models.base import TimestampMixin


class PurchaseRequest(TimestampMixin, db.Model):
    """Something a buyer is looking to purchase.

    Requests are intentionally separate from listings: a buyer describes what
    they need, while a listing describes what a producer has available.
    """

    __tablename__ = "purchase_requests"

    id = db.Column(db.Integer, primary_key=True)
    buyer_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    product_name = db.Column(db.String(100), nullable=False, index=True)
    description = db.Column(db.Text)
    quantity = db.Column(db.Numeric(12, 2), nullable=False)
    unit = db.Column(db.String(20), nullable=False, default="kg")
    budget = db.Column(db.Numeric(12, 2))
    county = db.Column(db.String(60), nullable=False)
    town = db.Column(db.String(60), nullable=False)
    status = db.Column(db.String(20), nullable=False, default="open", index=True)

    buyer = db.relationship("User", back_populates="purchase_requests")

    @property
    def is_open(self) -> bool:
        return self.status == "open"

    def __repr__(self) -> str:
        return f"PurchaseRequest('{self.product_name}', {self.quantity}{self.unit})"
