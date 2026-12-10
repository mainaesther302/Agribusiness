"""Account settings forms."""

from flask_login import current_user
from flask_wtf import FlaskForm
from wtforms import EmailField, PasswordField, StringField, SubmitField
from wtforms.validators import DataRequired, Email, EqualTo, Length, Optional, ValidationError

from src.extensions import db
from src.models import User


class UpdateAccountForm(FlaskForm):
    username = StringField(
        "Username", validators=[DataRequired(), Length(min=2, max=50)]
    )
    email = EmailField("Email", validators=[DataRequired(), Email()])
    full_name = StringField("Full name", validators=[Optional(), Length(max=80)])
    phone_number = StringField(
        "Phone number", validators=[Optional(), Length(max=20)]
    )
    county = StringField("County", validators=[Optional(), Length(max=60)])
    town = StringField("Town / area", validators=[Optional(), Length(max=60)])
    update_profile = SubmitField("Save profile")

    def validate_username(self, username):
        if username.data == current_user.username:
            return
        user = db.session.scalar(db.select(User).filter_by(username=username.data))
        if user:
            raise ValidationError("That username is already taken.")

    def validate_email(self, email):
        if email.data.lower() == current_user.email.lower():
            return
        user = db.session.scalar(db.select(User).filter_by(email=email.data.lower()))
        if user:
            raise ValidationError("An account with that email already exists.")


class UpdatePasswordForm(FlaskForm):
    current_password = PasswordField(
        "Current password", validators=[DataRequired()]
    )
    password = PasswordField("New password", validators=[DataRequired(), Length(min=6)])
    confirm_password = PasswordField(
        "Confirm new password",
        validators=[DataRequired(), EqualTo("password", message="Passwords must match.")],
    )
    update_password = SubmitField("Update password")

    def validate_current_password(self, current_password):
        if not current_user.check_password(current_password.data):
            raise ValidationError("Your current password is incorrect.")
