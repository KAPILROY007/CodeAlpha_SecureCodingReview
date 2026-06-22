import os
import sqlite3
from flask import Flask, request, render_template_string
from werkzeug.security import check_password_hash

app = Flask(__name__)

# Secret is stored outside source code
app.secret_key = os.environ.get("FLASK_SECRET_KEY")

if not app.secret_key:
    raise RuntimeError("Set FLASK_SECRET_KEY before starting the application.")

HTML = """
<h2>Secure Login Page</h2>
<form method="POST">
    Username: <input type="text" name="username" maxlength="30" required><br><br>
    Password: <input type="password" name="password" maxlength="100" required><br><br>
    <input type="submit" value="Login">
</form>
<p>{{ message }}</p>
"""

def get_connection():
    connection = sqlite3.connect("users.db")
    connection.row_factory = sqlite3.Row
    return connection

@app.route("/", methods=["GET", "POST"])
def login():
    message = ""

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        if not username or not password:
            return render_template_string(
                HTML,
                message="Username and password are required."
            )

        if len(username) > 30 or len(password) > 100:
            return render_template_string(
                HTML,
                message="Invalid input length."
            )

        connection = get_connection()
        cursor = connection.cursor()

        # Parameterized query prevents SQL injection
        cursor.execute(
            "SELECT username, password_hash FROM users WHERE username = ?",
            (username,)
        )

        user = cursor.fetchone()
        connection.close()

        # Password hash comparison
        if user and check_password_hash(user["password_hash"], password):
            message = "Login successful"
        else:
            message = "Invalid username or password"

    return render_template_string(HTML, message=message)

if __name__ == "__main__":
    app.run(debug=False)