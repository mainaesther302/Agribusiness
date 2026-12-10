"""Marketplace routes for listings and purchase requests."""

from flask import Blueprint, abort, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required
from sqlalchemy.exc import SQLAlchemyError

from src.extensions import db
from src.forms import BuyForm, SellForm
from src.models import Listing, PurchaseRequest

market = Blueprint("market", __name__)


def _require_contact():
    """Marketplace posts need a phone number so buyers and sellers can talk."""
    if current_user.phone_number:
        return None
    flash(
        "Add a phone number to your profile before posting to the marketplace.",
        "warning",
    )
    return redirect(url_for("auth.account"))


def _prefill_location(form):
    if request.method == "GET":
        form.county.data = current_user.county
        form.town.data = current_user.town


@market.route("/buy", methods=["GET", "POST"])
@login_required
def buy():
    redirect_response = _require_contact()
    if redirect_response:
        return redirect_response

    form = BuyForm()
    _prefill_location(form)

    if form.validate_on_submit():
        purchase_request = PurchaseRequest(
            buyer_id=current_user.id,
            product_name=form.product_name.data.strip(),
            description=(form.description.data or "").strip() or None,
            quantity=form.quantity.data,
            unit=form.unit.data,
            budget=form.budget.data,
            county=form.county.data.strip(),
            town=form.town.data.strip(),
        )
        db.session.add(purchase_request)
        try:
            db.session.commit()
        except SQLAlchemyError:
            db.session.rollback()
            flash("Your request could not be saved. Please try again.", "danger")
        else:
            flash("Your purchase request has been posted.", "success")
            return redirect(url_for("main.home"))

    return render_template(
        "pages/buy.html",
        title="Buy",
        form=form,
    )


@market.route("/sell", methods=["GET", "POST"])
@login_required
def sell():
    redirect_response = _require_contact()
    if redirect_response:
        return redirect_response

    form = SellForm()
    _prefill_location(form)

    if form.validate_on_submit():
        listing = Listing(
            seller_id=current_user.id,
            product_name=form.product_name.data.strip(),
            description=(form.description.data or "").strip() or None,
            category=form.category.data or None,
            price=form.price.data,
            quantity=form.quantity.data,
            unit=form.unit.data,
            county=form.county.data.strip(),
            town=form.town.data.strip(),
        )
        db.session.add(listing)
        try:
            db.session.commit()
        except SQLAlchemyError:
            db.session.rollback()
            flash("Your listing could not be saved. Please try again.", "danger")
        else:
            flash("Your listing has been published.", "success")
            return redirect(url_for("main.home"))

    return render_template("pages/sell.html", title="Sell", form=form)


@market.route("/sell/<int:listing_id>/sold", methods=["POST"])
@login_required
def mark_listing_sold(listing_id):
    listing = db.get_or_404(Listing, listing_id)
    if listing.seller_id != current_user.id:
        abort(403)

    listing.status = "sold"
    db.session.commit()
    flash("Listing marked as sold.", "success")
    return redirect(url_for("auth.account"))


@market.route("/sell/<int:listing_id>/delete", methods=["POST"])
@login_required
def delete_listing(listing_id):
    listing = db.get_or_404(Listing, listing_id)
    if listing.seller_id != current_user.id:
        abort(403)

    db.session.delete(listing)
    db.session.commit()
    flash("Listing deleted.", "success")
    return redirect(url_for("auth.account"))


@market.route("/buy/<int:request_id>/fulfilled", methods=["POST"])
@login_required
def mark_request_fulfilled(request_id):
    purchase_request = db.get_or_404(PurchaseRequest, request_id)
    if purchase_request.buyer_id != current_user.id:
        abort(403)

    purchase_request.status = "fulfilled"
    db.session.commit()
    flash("Purchase request marked as fulfilled.", "success")
    return redirect(url_for("auth.account"))


@market.route("/buy/<int:request_id>/delete", methods=["POST"])
@login_required
def delete_purchase_request(request_id):
    purchase_request = db.get_or_404(PurchaseRequest, request_id)
    if purchase_request.buyer_id != current_user.id:
        abort(403)

    db.session.delete(purchase_request)
    db.session.commit()
    flash("Purchase request deleted.", "success")
    return redirect(url_for("auth.account"))
