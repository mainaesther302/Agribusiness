# Agribusiness (MacaFarm)

A Flask marketplace that connects agricultural producers with buyers. Producers
publish listings, buyers post purchase requests, and both sides contact each
other directly.

## Stack

- Flask app factory with blueprints
- Flask-SQLAlchemy + SQLite (any SQLAlchemy URL works)
- Flask-Login for sessions
- Flask-WTF for forms and CSRF protection
- Flask-Mail for password reset and contact email
- Bootstrap 5 served from `src/static`

## Project layout

```text
app.py                     # development entry point
src/
  __init__.py              # create_app() factory
  config.py                # environment-backed configuration
  extensions.py            # db, bcrypt, login, mail, csrf
  constants.py             # units, categories, statuses
  models/
    user.py                # account, profile and reset tokens
    listing.py             # produce offered for sale
    purchase_request.py    # produce a buyer wants
  forms/                   # auth, account, market and contact forms
  views/
    main.py                # home and contact
    auth.py                # register, login, account, reset
    market.py              # buy, sell, delete own posts
  utils/emails.py          # email helpers
  templates/
    base.html              # shared layout
    components/            # navbar, flash messages, footer
    macros/forms.html      # form field rendering
    pages/                 # home, buy, sell, contact, account
    auth/                  # login, register, reset
    errors/                # 400, 401, 403, 404, 500
  static/                  # Bootstrap, app CSS and images
```

## Getting started

```bash
python3.10 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
cp .env.example .env
python -c "import secrets; print(secrets.token_hex(32))"
```

Put the generated value in `SECRET_KEY`. The default database is
`sqlite:///app.db`, which Flask-SQLAlchemy stores in `instance/app.db`.

Run the app:

```bash
make dev
# or
python app.py
```

Then open <http://127.0.0.1:5000/>.

## Demo data

Seed the database with demo producers, buyers, listings and purchase requests:

```bash
python scripts/seed.py
# or
make seed
```

The seeder is idempotent, so running it again will not create duplicates.
All demo accounts use the password `Demo1234!`; log in as
`grace@macafarm.demo` to see the populated dashboard.

## Configuration

All settings are read from `.env`:

| Variable | Purpose |
| --- | --- |
| `SECRET_KEY` | Session and reset-token signing |
| `SQLALCHEMY_DATABASE_URI` | Database connection string |
| `MAIL_SERVER`, `MAIL_PORT` | SMTP server |
| `MAIL_USE_TLS`, `MAIL_USE_SSL` | SMTP transport security |
| `MAIL_USERNAME`, `MAIL_PASSWORD` | SMTP credentials |
| `MAIL_DEFAULT_SENDER` | From address |
| `MAIL_SUPPRESS_SEND` | Log emails instead of sending them |

Set `MAIL_SUPPRESS_SEND=true` locally if you do not have SMTP credentials. The
password reset link is written to the app log.

## Data model

- `User` owns the account and contact profile (`full_name`, `phone_number`,
  `county`, `town`).
- `Listing` is a producer's offer: product, price per unit, quantity, unit,
  county/town and status.
- `PurchaseRequest` is a buyer's want: product, quantity, unit, optional budget,
  county/town and status.

Contact details are stored once on the user and reused across their posts.
There are no postal codes.

## Routes

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/` | Marketplace dashboard |
| `GET/POST` | `/contact` | Contact form |
| `GET/POST` | `/register` | Create an account |
| `GET/POST` | `/login` | Log in |
| `GET` | `/logout` | Log out |
| `GET/POST` | `/account` | Profile, password and own posts |
| `POST` | `/account/delete` | Delete account and posts |
| `GET/POST` | `/reset-password` | Request a reset link |
| `GET/POST` | `/reset-password/<token>` | Choose a new password |
| `GET/POST` | `/buy` | Post a purchase request |
| `GET/POST` | `/sell` | Publish a listing |
| `POST` | `/sell/<id>/sold` | Mark an owned listing as sold |
| `POST` | `/sell/<id>/delete` | Delete an owned listing |
| `POST` | `/buy/<id>/fulfilled` | Mark an owned request as fulfilled |
| `POST` | `/buy/<id>/delete` | Delete an owned request |

## License

Project is licensed under an [MIT License](./LICENSE).
