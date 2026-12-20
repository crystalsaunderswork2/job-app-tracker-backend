# Job App Tracker Backend

## Setup

Create and activate a virtual environment:

    python3 -m venv .venv
    source .venv/bin/activate

Install dependencies:

    pip install -r requirements.txt

## Environment variables

Copy the example file to create your own .env:

    cp .env.example .env

Then open .env and set real values for:

- JWT_SECRET_KEY — the secret key used to sign login tokens
- DATABASE_URL — the database connection URL (for local development, sqlite:///dev.db works)

Never commit your real .env file. It's already listed in .gitignore.

## Run the app

With the virtual environment activated, from the project root:

    flask --app job_tracker run

The server starts at http://127.0.0.1:5000. Press Ctrl+C to stop it.