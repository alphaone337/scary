# vulnerable_test_app.py
from flask import Flask, request, render_template_string
import sqlite3
import os

app = Flask(__name__)

# Vulnerability 1: Hardcoded secrets
SECRET_KEY = "super_secret_password_123"
DATABASE_PASSWORD = "admin123"

@app.route('/')
def home():
    return '''
    <h1>Vulnerable Test App</h1>
    <form action="/search" method="GET">
        <input type="text" name="query" placeholder="Search users">
        <button type="submit">Search</button>
    </form>
    <br>
    <a href="/profile?user=admin">Admin Profile</a>
    '''

# Vulnerability 2: SQL Injection
@app.route('/search')
def search():
    query = request.args.get('query', '')
    conn = sqlite3.connect('users.db')
    # Vulnerable: Direct string concatenation
    sql = f"SELECT * FROM users WHERE name LIKE '%{query}%'"
    results = conn.execute(sql).fetchall()
    conn.close()
    return f"Results: {results}"

# Vulnerability 3: Command Injection
@app.route('/ping')
def ping():
    host = request.args.get('host', 'localhost')
    # Vulnerable: Direct command execution
    result = os.system(f"ping -c 1 {host}")
    return f"Ping result: {result}"

# Vulnerability 4: XSS (Cross-Site Scripting)
@app.route('/profile')
def profile():
    user = request.args.get('user', 'guest')
    # Vulnerable: No output encoding
    template = f"<h2>Welcome {user}!</h2><p>Your profile data here</p>"
    return render_template_string(template)

if __name__ == '__main__':
    # Vulnerability 5: Debug mode in production
    app.run(debug=True, host='0.0.0.0')