# Agribusiness (MacaFarm)

A Flask marketplace that connects agricultural producers with buyers. Producers
publish listings, buyers post purchase requests, and both sides contact each
other directly.

## Getting started

```bash
python3.10 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
cp .env.example .env # input needed environmental variables here
```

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
`ruth@macafarm.demo` to see the populated dashboard.

## License

Project is licensed under an [MIT License](./LICENSE).
