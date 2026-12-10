"""
These are Public pages available to unauthenticated users. Include home and
contact endpoints.
"""

from flask import Blueprint, flash, redirect, render_template, url_for

from src.extensions import db
from src.forms import ContactForm
from src.models import Listing, PurchaseRequest
from src.utils.emails import send_contact_message

main = Blueprint("main", __name__)


@main.route("/")
@main.route("/home")
def home():
    """Dashboard of current listings and buyer requests."""
    listings = (
        db.session.scalars(
            db.select(Listing)
            .where(Listing.status == "active")
            .order_by(Listing.created_at.desc())
        )
        .unique()
        .all()
    )
    requests = (
        db.session.scalars(
            db.select(PurchaseRequest)
            .where(PurchaseRequest.status == "open")
            .order_by(PurchaseRequest.created_at.desc())
        )
        .unique()
        .all()
    )
    return render_template(
        "pages/index.html",
        title="Home",
        listings=listings,
        requests=requests,
    )


@main.route("/contact", methods=["GET", "POST"])
def contact():
    form = ContactForm()
    if form.validate_on_submit():
        sent = send_contact_message(
            form.full_name.data.strip(),
            form.email.data.strip(),
            form.message.data.strip(),
        )
        if sent:
            flash("Thanks! Your message has been sent.", "success")
            return redirect(url_for("main.contact"))
        flash(
            "Your message could not be sent right now. Please try again later.",
            "warning",
        )
    return render_template(
        "pages/contact.html",
        title="Contact",
        form=form,
    )
