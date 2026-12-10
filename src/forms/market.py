"""Forms for marketplace listings and buyer requests."""

from flask_wtf import FlaskForm
from wtforms import (
    DecimalField,
    SelectField,
    StringField,
    SubmitField,
    TextAreaField,
)
from wtforms.validators import DataRequired, InputRequired, Length, NumberRange, Optional

from src.constants import CATEGORIES, UNITS

UNIT_CHOICES = [(unit, unit) for unit in UNITS]
CATEGORY_CHOICES = [("", "Select a category")] + [
    (category, category) for category in CATEGORIES
]


class BuyForm(FlaskForm):
    """A buyer describing what they want to purchase."""

    product_name = StringField(
        "Product", validators=[DataRequired(), Length(min=2, max=100)]
    )
    description = TextAreaField("Details", validators=[Optional(), Length(max=1000)])
    quantity = DecimalField(
        "Quantity", places=2, validators=[InputRequired(), NumberRange(min=0.01)]
    )
    unit = SelectField("Unit", choices=UNIT_CHOICES, default="kg")
    budget = DecimalField(
        "Budget (optional)",
        places=2,
        validators=[Optional(), NumberRange(min=0)],
    )
    county = StringField(
        "County", validators=[DataRequired(), Length(min=2, max=60)]
    )
    town = StringField(
        "Town / area", validators=[DataRequired(), Length(min=2, max=60)]
    )
    submit = SubmitField("Post request")


class SellForm(FlaskForm):
    """A producer offering produce for sale."""

    product_name = StringField(
        "Product", validators=[DataRequired(), Length(min=2, max=100)]
    )
    description = TextAreaField("Description", validators=[Optional(), Length(max=1000)])
    category = SelectField("Category", choices=CATEGORY_CHOICES, validators=[Optional()])
    price = DecimalField(
        "Price per unit",
        places=2,
        validators=[InputRequired(), NumberRange(min=0.01)],
    )
    quantity = DecimalField(
        "Quantity available",
        places=2,
        validators=[InputRequired(), NumberRange(min=0.01)],
    )
    unit = SelectField("Unit", choices=UNIT_CHOICES, default="kg")
    county = StringField(
        "County", validators=[DataRequired(), Length(min=2, max=60)]
    )
    town = StringField(
        "Town / area", validators=[DataRequired(), Length(min=2, max=60)]
    )
    submit = SubmitField("Publish listing")
