"""Application forms."""

from src.forms.account import UpdateAccountForm, UpdatePasswordForm
from src.forms.auth import (
    LoginForm,
    RegistrationForm,
    RequestResetForm,
    ResetPasswordForm,
)
from src.forms.contact import ContactForm
from src.forms.market import BuyForm, SellForm

__all__ = [
    "BuyForm",
    "ContactForm",
    "LoginForm",
    "RegistrationForm",
    "RequestResetForm",
    "ResetPasswordForm",
    "SellForm",
    "UpdateAccountForm",
    "UpdatePasswordForm",
]
