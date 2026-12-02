import os
import sqlite3
import hashlib
import json

from datetime import datetime
from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    get_flashed_messages
)

app = Flask(__name__)

# Load the secret key from the environment variable
app.secret_key = os.environ.get("SECRET_KEY")

if not app.secret_key:
    raise RuntimeError(
        "SECRET_KEY is missing. Set it in your terminal before running the app."
    )

# Use the project folder as the database location
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DATABASE = os.path.join(BASE_DIR, "records.db")


# Connect to the database
def connect_db():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


# Create database tables without deleting existing records
def create_table():
    with connect_db() as connection:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS records (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                phone TEXT,
                fingerprint TEXT UNIQUE NOT NULL,
                created_at TEXT NOT NULL
            )
        """)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS statistics (
                id INTEGER PRIMARY KEY CHECK (id = 1),
                duplicate_attempts INTEGER DEFAULT 0,
                deleted_records INTEGER DEFAULT 0
            )
        """)

        connection.execute("""
            INSERT OR IGNORE INTO statistics
            (id, duplicate_attempts, deleted_records)
            VALUES (1, 0, 0)
        """)


# Generate a unique fingerprint
def generate_fingerprint(name, email):

    data = {
        "name": name.strip().lower(),
        "email": email.strip().lower()
    }

    content = json.dumps(data, sort_keys=True)

    return hashlib.sha256(content.encode()).hexdigest()


# Get dashboard statistics
def get_dashboard_data():

    with connect_db() as connection:

        total = connection.execute(
            "SELECT COUNT(*) FROM records"
        ).fetchone()[0]

        stats = connection.execute(
            "SELECT * FROM statistics WHERE id = 1"
        ).fetchone()

    return {
        "total_records": total,
        "duplicate_attempts": stats["duplicate_attempts"],
        "deleted_records": stats["deleted_records"]
    }


# Display dashboard and database records
def show_result():

    with connect_db() as connection:

        records = connection.execute(
            "SELECT * FROM records ORDER BY id DESC"
        ).fetchall()

    dashboard = get_dashboard_data()

    messages = get_flashed_messages(with_categories=True)

    status = messages[-1][0] if messages else None
    message = messages[-1][1] if messages else None

    return render_template(
        "index.html",
        records=records,
        message=message,
        status=status,
        dashboard=dashboard
    )


# Home page
@app.route("/")
def home():
    return show_result()


# Add and validate records
@app.route("/add", methods=["POST"])
def add_record():

    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip().lower()
    phone = request.form.get("phone", "").strip()

    if len(name) < 2 or len(name) > 100:
        flash("Enter a valid name (2–100 characters).", "error")
        return redirect(url_for("home"))

    if "@" not in email or "." not in email.split("@")[-1]:
        flash("Enter a valid email address.", "error")
        return redirect(url_for("home"))

    if len(phone) > 30:
        flash("Phone number is too long.", "error")
        return redirect(url_for("home"))

    fingerprint = generate_fingerprint(name, email)

    with connect_db() as connection:

        # Detect exact duplicate records
        existing = connection.execute(
            "SELECT id FROM records WHERE fingerprint = ?",
            (fingerprint,)
        ).fetchone()

        if existing:

            connection.execute("""
                UPDATE statistics
                SET duplicate_attempts = duplicate_attempts + 1
                WHERE id = 1
            """)

            flash(
                "Duplicate record detected. This entry already exists.",
                "duplicate"
            )

            return redirect(url_for("home"))

        # Check for similar names
        similar = connection.execute(
            "SELECT id FROM records "
            "WHERE lower(trim(name)) = ? LIMIT 1",
            (name.lower(),)
        ).fetchone()

        # Save the new unique record
        connection.execute("""
            INSERT INTO records
            (name, email, phone, fingerprint, created_at)
            VALUES (?, ?, ?, ?, ?)
        """, (
            name,
            email,
            phone,
            fingerprint,
            datetime.now().isoformat()
        ))

    if similar:

        flash(
            "Unique record saved, but a similar name exists. "
            "Please review it to avoid a false positive.",
            "review"
        )

    else:

        flash(
            "New verified record saved successfully!",
            "success"
        )

    return redirect(url_for("home"))


# Delete records
@app.route("/delete/<int:record_id>", methods=["POST"])
def delete_record(record_id):

    with connect_db() as connection:

        result = connection.execute(
            "DELETE FROM records WHERE id = ?",
            (record_id,)
        )

        if result.rowcount > 0:

            connection.execute("""
                UPDATE statistics
                SET deleted_records = deleted_records + 1
                WHERE id = 1
            """)

            flash("Record deleted successfully!", "success")

        else:

            flash("Record not found.", "error")

    return redirect(url_for("home"))


# Application health check
@app.route("/health")
def health():
    return {"status": "running"}


# Initialize the database
create_table()


# Run application locally
if __name__ == "__main__":
    app.run(debug=True)