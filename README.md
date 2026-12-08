# Agribusiness

A Flask web application for connecting agricultural producers and consumers. Users can create accounts, browse listings, and submit forms to advertise produce or express purchasing needs.

## Getting started

### 1. Clone the repository

```bash
git clone https://github.com/mainaesther302/Agribusiness.git
cd Agribusiness
```

### 2. Create a virtual environment

Confirm the active Python version:

```bash
python --version
```

It should report Python is available, preferably v3.10.

```bash
# for linux/macOS
python3.10 -m venv .venv
source .venv/bin/activate
```

```powershell
# for windows
py -3.10 -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
(.venv) $ pip install --upgrade pip
(.venv) $ pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root by copying contents of the `.env-example` file:

```bash
cp .env-example .env
```

Generate a secret key using:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Use the generated value for `SECRET_KEY`.

### 5. Start the application

```bash
python run.py
```

Open:

```text
http://127.0.0.1:5000/
```

Stop the server with `Ctrl+C`.

## License

Project is licensed under an [MIT License](./LICENSE)
