from flask import Flask, request, render_template_string
import sqlite3
import os

app = Flask(__name__)

# Vulnerability: hardcoded secret key
app.secret_key = "mysecretkey"

HTML = """
<h2>Vulnerable Login Page</h2>

<form method="POST">
    Username: <input type="text" name="username" required><br><br>
    Password: <input type="password" name="password" required><br><br>
    <input type="submit" value="Login">
</form>

<p>{{ message }}</p>
"""

@app.route("/", methods=["GET", "POST"])
def login():
    message = ""

    if request.method == "POST":
        # These names must match the HTML input names above
        username = request.form.get("username", "")
        password = request.form.get("password", "")

        connection = sqlite3.connect("users.db")
        cursor = connection.cursor()

        # Vulnerability for Secure Coding Review demonstration:
        # User input is inserted directly into the SQL query.
        query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
        cursor.execute(query)

        user = cursor.fetchone()
        connection.close()

        if user:
            message = "Login successful"
        else:
            message = "Invalid username or password"

    return render_template_string(HTML, message=message)

@app.route("/run")
def run_command():
    # Vulnerability for Secure Coding Review demonstration:
    # Do not expose this route outside your local lab.
    command = request.args.get("cmd", "")
    output = os.popen(command).read()
    return output

if __name__ == "__main__":
    # Vulnerability: debug mode enabled
    app.run(debug=True)