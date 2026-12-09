"""Populate the database with demo marketplace data.

Run from the project root:

    python scripts/seed.py
    # or
    python -m scripts.seed

The script is idempotent: demo users are matched by email and posts by
owner + product name, so running it again will not duplicate anything.
"""

from __future__ import annotations

import sys
from datetime import datetime, timedelta, timezone
from decimal import Decimal
from pathlib import Path

# Allow `python scripts/seed.py` as well as `python -m scripts.seed`.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src import create_app  # noqa: E402
from src.extensions import db  # noqa: E402
from src.models import Listing, PurchaseRequest, User  # noqa: E402

DEMO_DOMAIN = "macafarm.demo"
DEMO_PASSWORD = "Demo1234!"

USERS = [
    {
        "username": "grace",
        "email": f"grace@{DEMO_DOMAIN}",
        "full_name": "Grace Wanjiku",
        "phone_number": "0712 345 001",
        "county": "Nyeri",
        "town": "Karatina",
    },
    {
        "username": "peter",
        "email": f"peter@{DEMO_DOMAIN}",
        "full_name": "Peter Otieno",
        "phone_number": "0712 345 002",
        "county": "Kisumu",
        "town": "Ahero",
    },
    {
        "username": "mary",
        "email": f"mary@{DEMO_DOMAIN}",
        "full_name": "Mary Mwangi",
        "phone_number": "0712 345 003",
        "county": "Kiambu",
        "town": "Ruiru",
    },
    {
        "username": "joseph",
        "email": f"joseph@{DEMO_DOMAIN}",
        "full_name": "Joseph Kimani",
        "phone_number": "0712 345 004",
        "county": "Nakuru",
        "town": "Naivasha",
    },
    {
        "username": "esther",
        "email": f"esther@{DEMO_DOMAIN}",
        "full_name": "Esther Maina",
        "phone_number": "0712 345 005",
        "county": "Nairobi",
        "town": "Westlands",
    },
    {
        "username": "david",
        "email": f"david@{DEMO_DOMAIN}",
        "full_name": "David Ochieng",
        "phone_number": "0712 345 006",
        "county": "Mombasa",
        "town": "Nyali",
    },
]

LISTINGS = [
    {
        "seller": f"grace@{DEMO_DOMAIN}",
        "product_name": "Hass Avocados",
        "description": "Tree-ripened Hass avocados, sorted and packed in 10 kg crates.",
        "category": "Fruit",
        "price": Decimal("120.00"),
        "quantity": Decimal("500.00"),
        "unit": "kg",
        "county": "Nyeri",
        "town": "Karatina",
        "status": "active",
        "age_days": 1,
    },
    {
        "seller": f"grace@{DEMO_DOMAIN}",
        "product_name": "Macadamia Nuts",
        "description": "Dry macadamia nuts, Grade A, ready for collection or delivery.",
        "category": "Nuts",
        "price": Decimal("450.00"),
        "quantity": Decimal("300.00"),
        "unit": "kg",
        "county": "Nyeri",
        "town": "Karatina",
        "status": "active",
        "age_days": 2,
    },
    {
        "seller": f"peter@{DEMO_DOMAIN}",
        "product_name": "Fresh Tomatoes",
        "description": "Firm red tomatoes harvested this week. Ideal for hotels and retailers.",
        "category": "Vegetables",
        "price": Decimal("80.00"),
        "quantity": Decimal("250.00"),
        "unit": "kg",
        "county": "Kisumu",
        "town": "Ahero",
        "status": "active",
        "age_days": 1,
    },
    {
        "seller": f"peter@{DEMO_DOMAIN}",
        "product_name": "Green Maize",
        "description": "Fresh green maize in sacks, suitable for roasting or milling.",
        "category": "Grains",
        "price": Decimal("55.00"),
        "quantity": Decimal("1000.00"),
        "unit": "kg",
        "county": "Kisumu",
        "town": "Ahero",
        "status": "active",
        "age_days": 4,
    },
    {
        "seller": f"mary@{DEMO_DOMAIN}",
        "product_name": "French Beans",
        "description": "Export-grade French beans, packed and cooled on the same day.",
        "category": "Vegetables",
        "price": Decimal("140.00"),
        "quantity": Decimal("180.00"),
        "unit": "kg",
        "county": "Kiambu",
        "town": "Ruiru",
        "status": "active",
        "age_days": 2,
    },
    {
        "seller": f"mary@{DEMO_DOMAIN}",
        "product_name": "Hass Avocados",
        "description": "Small-farm avocados with a good oil content. Collection in Ruiru.",
        "category": "Fruit",
        "price": Decimal("130.00"),
        "quantity": Decimal("220.00"),
        "unit": "kg",
        "county": "Kiambu",
        "town": "Ruiru",
        "status": "active",
        "age_days": 3,
    },
    {
        "seller": f"joseph@{DEMO_DOMAIN}",
        "product_name": "Sweet Bananas",
        "description": "Ripe sweet bananas from Naivasha, sold by the bunch or in bulk.",
        "category": "Fruit",
        "price": Decimal("70.00"),
        "quantity": Decimal("400.00"),
        "unit": "kg",
        "county": "Nakuru",
        "town": "Naivasha",
        "status": "active",
        "age_days": 5,
    },
    {
        "seller": f"joseph@{DEMO_DOMAIN}",
        "product_name": "Irish Potatoes",
        "description": "Clean, graded potatoes in 50 kg bags. Transport can be arranged.",
        "category": "Vegetables",
        "price": Decimal("45.00"),
        "quantity": Decimal("800.00"),
        "unit": "kg",
        "county": "Nakuru",
        "town": "Naivasha",
        "status": "active",
        "age_days": 6,
    },
    {
        "seller": f"mary@{DEMO_DOMAIN}",
        "product_name": "Fresh Milk",
        "description": "Daily fresh milk from a small dairy herd. Delivered cold.",
        "category": "Dairy",
        "price": Decimal("60.00"),
        "quantity": Decimal("200.00"),
        "unit": "litre",
        "county": "Kiambu",
        "town": "Ruiru",
        "status": "active",
        "age_days": 1,
    },
    {
        "seller": f"peter@{DEMO_DOMAIN}",
        "product_name": "Sukuma Wiki",
        "description": "Leafy kale, freshly harvested and bundled. Currently sold out.",
        "category": "Vegetables",
        "price": Decimal("35.00"),
        "quantity": Decimal("0.00"),
        "unit": "kg",
        "county": "Kisumu",
        "town": "Ahero",
        "status": "sold",
        "age_days": 8,
    },
]

PURCHASE_REQUESTS = [
    {
        "buyer": f"esther@{DEMO_DOMAIN}",
        "product_name": "Macadamia Nuts",
        "description": "Looking for dry Grade A macadamia nuts for a small processing business.",
        "quantity": Decimal("200.00"),
        "unit": "kg",
        "budget": Decimal("90000.00"),
        "county": "Nairobi",
        "town": "Westlands",
        "status": "open",
        "age_days": 1,
    },
    {
        "buyer": f"esther@{DEMO_DOMAIN}",
        "product_name": "Hass Avocados",
        "description": "Need ripe avocados for a weekend restaurant order.",
        "quantity": Decimal("50.00"),
        "unit": "kg",
        "budget": Decimal("7000.00"),
        "county": "Nairobi",
        "town": "Westlands",
        "status": "open",
        "age_days": 2,
    },
    {
        "buyer": f"david@{DEMO_DOMAIN}",
        "product_name": "Fresh Tomatoes",
        "description": "Weekly supply for a grocery shop in Nyali.",
        "quantity": Decimal("100.00"),
        "unit": "kg",
        "budget": Decimal("9000.00"),
        "county": "Mombasa",
        "town": "Nyali",
        "status": "open",
        "age_days": 1,
    },
    {
        "buyer": f"david@{DEMO_DOMAIN}",
        "product_name": "Green Maize",
        "description": "Buying green maize in bulk for a roadside roasting business.",
        "quantity": Decimal("500.00"),
        "unit": "kg",
        "budget": Decimal("30000.00"),
        "county": "Mombasa",
        "town": "Nyali",
        "status": "open",
        "age_days": 3,
    },
    {
        "buyer": f"esther@{DEMO_DOMAIN}",
        "product_name": "Fresh Milk",
        "description": "Daily milk supply for a cafe. Already fulfilled.",
        "quantity": Decimal("100.00"),
        "unit": "litre",
        "budget": Decimal("6500.00"),
        "county": "Nairobi",
        "town": "Westlands",
        "status": "fulfilled",
        "age_days": 5,
    },
    {
        "buyer": f"david@{DEMO_DOMAIN}",
        "product_name": "Irish Potatoes",
        "description": "Looking for clean graded potatoes for a chips business.",
        "quantity": Decimal("300.00"),
        "unit": "kg",
        "budget": Decimal("15000.00"),
        "county": "Mombasa",
        "town": "Nyali",
        "status": "open",
        "age_days": 4,
    },
]


def _timestamp(days_ago: int) -> datetime:
    return datetime.now(timezone.utc) - timedelta(days=days_ago)


def seed() -> dict[str, int]:
    """Create any missing demo records and return creation counts."""
    app = create_app()
    counts = {"users": 0, "listings": 0, "requests": 0}

    with app.app_context():
        users_by_email = {}

        for data in USERS:
            user = db.session.scalar(db.select(User).filter_by(email=data["email"]))
            if user is None:
                user = User(username=data["username"], email=data["email"])
                user.set_password(DEMO_PASSWORD)
                user.full_name = data["full_name"]
                user.phone_number = data["phone_number"]
                user.county = data["county"]
                user.town = data["town"]
                db.session.add(user)
                counts["users"] += 1
            users_by_email[data["email"]] = user

        db.session.flush()

        for data in LISTINGS:
            seller = users_by_email[data["seller"]]
            existing = db.session.scalar(
                db.select(Listing).filter_by(
                    seller_id=seller.id, product_name=data["product_name"]
                )
            )
            if existing is not None:
                continue

            listing = Listing(
                seller_id=seller.id,
                product_name=data["product_name"],
                description=data["description"],
                category=data["category"],
                price=data["price"],
                quantity=data["quantity"],
                unit=data["unit"],
                county=data["county"],
                town=data["town"],
                status=data["status"],
                created_at=_timestamp(data["age_days"]),
                updated_at=_timestamp(data["age_days"]),
            )
            db.session.add(listing)
            counts["listings"] += 1

        for data in PURCHASE_REQUESTS:
            buyer = users_by_email[data["buyer"]]
            existing = db.session.scalar(
                db.select(PurchaseRequest).filter_by(
                    buyer_id=buyer.id, product_name=data["product_name"]
                )
            )
            if existing is not None:
                continue

            purchase_request = PurchaseRequest(
                buyer_id=buyer.id,
                product_name=data["product_name"],
                description=data["description"],
                quantity=data["quantity"],
                unit=data["unit"],
                budget=data["budget"],
                county=data["county"],
                town=data["town"],
                status=data["status"],
                created_at=_timestamp(data["age_days"]),
                updated_at=_timestamp(data["age_days"]),
            )
            db.session.add(purchase_request)
            counts["requests"] += 1

        try:
            db.session.commit()
        except Exception:
            db.session.rollback()
            raise

    return counts


def main() -> None:
    counts = seed()
    print("Demo data is ready.")
    print(f"  users created:    {counts['users']}")
    print(f"  listings created: {counts['listings']}")
    print(f"  requests created: {counts['requests']}")
    print()
    print(f"Demo login: grace@{DEMO_DOMAIN} / {DEMO_PASSWORD}")
    print(f"All demo accounts use the password: {DEMO_PASSWORD}")


if __name__ == "__main__":
    main()
