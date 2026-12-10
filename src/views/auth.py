"""Authentication, account settings and password reset routes."""

from urllib.parse import urljoin, urlparse

from flask import (
    Blueprint,
    flash,
    redirect,
    render_template,
    request,
    url_for,
)
from flask_login import (
    current_user,
    login_required,
    login_user,
    logout_user,
)
from sqlalchemy.exc import IntegrityError, SQLAlchemyError

from src.extensions import db
from src.forms import (
    LoginForm,
    RegistrationForm,
    RequestResetForm,
    ResetPasswordForm,
    UpdateAccountForm,
    UpdatePasswordForm,
)
from src.models import User
from src.utils.emails import send_password_reset_email

auth = Blueprint("auth", __name__)


def _is_safe_url(target: str) -> bool:
    """Only allow redirects that stay on this host."""
    if not target:
        return False
    host_url = urlparse(request.host_url)
    redirect_url = urlparse(urljoin(request.host_url, target))
    return (
        redirect_url.scheme in {"http", "https"}
        and host_url.netloc == redirect_url.netloc
    )


@auth.route("/register", methods=["GET", "POST"])
@auth.route("/sign-up", methods=["GET", "POST"])
@auth.route("/signup", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for("main.home"))

    form = RegistrationForm()
    if form.validate_on_submit():
        user = User(
            username=form.username.data.strip(),
            email=form.email.data.strip().lower(),
        )
        user.set_password(form.password.data)
        db.session.add(user)
        try:
            db.session.commit()
        except IntegrityError:
            db.session.rollback()
            flash("That account could not be created. Please try again.", "danger")
        else:
            flash("Your account was created. You can log in now.", "success")
            return redirect(url_for("auth.login"))

    return render_template("auth/register.html", title="Sign Up", form=form)


@auth.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("main.home"))

    form = LoginForm()
    if form.validate_on_submit():
        email = form.email.data.strip().lower()
        user = db.session.scalar(db.select(User).filter_by(email=email))

        if user and user.check_password(form.password.data):
            login_user(user, remember=form.remember.data)
            flash(f"Welcome back, {user.display_name}!", "success")

            next_page = request.args.get("next")
            if _is_safe_url(next_page):
                return redirect(next_page)
            return redirect(url_for("main.home"))

        flash("Invalid email or password.", "danger")

    return render_template("auth/login.html", title="Log In", form=form)


@auth.route("/logout")
@login_required
def logout():
    logout_user()
    flash("You have been logged out.", "info")
    return redirect(url_for("main.home"))


@auth.route("/account", methods=["GET", "POST"])
@auth.route("/settings", methods=["GET", "POST"])
@auth.route("/profile", methods=["GET", "POST"])
@login_required
def account():
    profile_form = UpdateAccountForm(obj=current_user)
    password_form = UpdatePasswordForm()

    if profile_form.update_profile.data and profile_form.validate_on_submit():
        current_user.username = profile_form.username.data.strip()
        current_user.email = profile_form.email.data.strip().lower()
        current_user.full_name = (profile_form.full_name.data or "").strip() or None
        current_user.phone_number = (
            profile_form.phone_number.data or ""
        ).strip() or None
        current_user.county = (profile_form.county.data or "").strip() or None
        current_user.town = (profile_form.town.data or "").strip() or None
        try:
            db.session.commit()
        except IntegrityError:
            db.session.rollback()
            flash("Those details are already in use by another account.", "danger")
        else:
            flash("Your profile has been updated.", "success")
            return redirect(url_for("auth.account"))

    if password_form.update_password.data and password_form.validate_on_submit():
        current_user.set_password(password_form.password.data)
        db.session.commit()
        flash("Your password has been updated.", "success")
        return redirect(url_for("auth.account"))

    return render_template(
        "pages/account.html",
        title="Account",
        profile_form=profile_form,
        password_form=password_form,
    )


@auth.route("/account/delete", methods=["POST"])
@login_required
def delete_account():
    user = db.session.get(User, current_user.id)
    if user is None:
        return redirect(url_for("main.home"))

    logout_user()
    db.session.delete(user)
    db.session.commit()
    flash("Your account and listings have been deleted.", "success")
    return redirect(url_for("main.home"))


@auth.route("/reset-password", methods=["GET", "POST"])
@auth.route("/reset_password", methods=["GET", "POST"])
def request_reset():
    if current_user.is_authenticated:
        return redirect(url_for("main.home"))

    form = RequestResetForm()
    if form.validate_on_submit():
        email = form.email.data.strip().lower()
        user = db.session.scalar(db.select(User).filter_by(email=email))
        if user is not None:
            send_password_reset_email(user)

        flash(
            "If an account exists for that email, reset instructions are on the way.",
            "info",
        )
        return redirect(url_for("auth.login"))

    return render_template("auth/request_reset.html", title="Reset Password", form=form)


@auth.route("/reset-password/<token>", methods=["GET", "POST"])
@auth.route("/reset_password/<token>", methods=["GET", "POST"])
def reset_token(token):
    if current_user.is_authenticated:
        return redirect(url_for("main.home"))

    user = User.verify_reset_token(token)
    if user is None:
        flash("That reset link is invalid or has expired.", "warning")
        return redirect(url_for("auth.request_reset"))

    form = ResetPasswordForm()
    if form.validate_on_submit():
        user.set_password(form.password.data)
        try:
            db.session.commit()
        except SQLAlchemyError:
            db.session.rollback()
            flash("Your password could not be updated. Please try again.", "danger")
        else:
            flash("Your password has been reset. You can log in now.", "success")
            return redirect(url_for("auth.login"))

    return render_template("auth/reset_token.html", title="Reset Password", form=form)
