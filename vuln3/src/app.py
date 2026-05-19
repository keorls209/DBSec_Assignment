from flask import Flask, request, jsonify, render_template_string
from pymongo import MongoClient
import os

app = Flask(__name__)

# Connect to MongoDB
mongo_uri = os.environ.get("MONGO_URI", "mongodb://admin_user:SecureAdminPassword2026!@mongodb_db:27017/auth_db?authSource=admin")
client = MongoClient(mongo_uri)
db = client.auth_db

# HTML Code for a beautiful visual login screen (Cleaned from any helpers)
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Vulnerable Portal</title>
    <style>
        body { font-family: Arial, sans-serif; background-color: #1a1a1a; color: white; display: flex; justify-content: center; align-items: center; height: 100vh; margin: 0; }
        .login-card { background: #2a2a2a; padding: 30px; border-radius: 8px; box-shadow: 0 4px 15px rgba(0,0,0,0.5); width: 320px; text-align: center; }
        h2 { margin-bottom: 20px; color: #00ffcc; }
        input[type="text"], input[type="password"] { width: 90%; padding: 10px; margin: 10px 0; border: 1px solid #444; background: #333; color: white; border-radius: 4px; }
        button { width: 97%; padding: 10px; background: #00ffcc; border: none; color: #1a1a1a; font-weight: bold; border-radius: 4px; cursor: pointer; font-size: 16px; margin-top: 15px;}
        button:hover { background: #00ccaa; }
        .result { margin-top: 20px; padding: 10px; border-radius: 4px; display: none; font-weight: bold; }
        .success { background: #155724; color: #d4edda; border: 1px solid #c3e6cb; display: block; }
        .fail { background: #721c24; color: #f8d7da; border: 1px solid #f5c6cb; display: block; }
    </style>
</head>
<body>
    <div class="login-card">
        <h2>Admin Authentication</h2>
        <input type="text" id="username" placeholder="Username">
        <input type="text" id="password" placeholder="Password">
        <button onclick="sendLogin()">Login</button>
        <div id="msgBox" class="result"></div>
    </div>

    <script>
        async function sendLogin() {
            const userVal = document.getElementById('username').value;
            const passVal = document.getElementById('password').value;
            
            // Real-world behavior: Sending exactly what the user inputs as a plain string
            const response = await fetch('/api/login', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ username: userVal, password: passVal })
            });
            
            const data = await response.json();
            const msgBox = document.getElementById('msgBox');
            msgBox.innerText = data.message + (data.flag ? "\\n\\n" + data.flag : "");
            
            if (response.ok) {
                msgBox.className = "result success";
            } else {
                msgBox.className = "result fail";
            }
        }
    </script>
</body>
</html>
"""

@app.route('/', methods=['GET'])
def index():
    # Show the visual webpage instead of just a raw text message
    return render_template_string(HTML_TEMPLATE)

@app.route('/api/login', methods=['POST'])
def login():
    data = request.json
    if not data or 'username' not in data or 'password' not in data:
        return jsonify({"status": "error", "message": "Missing credentials"}), 400

    username = data['username']
    password = data['password']

    # Vulnerable query to NoSQL Injection (Object injection via JSON)
    user = db.users.find_one({"username": username, "password": password})

    if user:
        return jsonify({
            "status": "success",
            "message": f"Welcome back, {user['username']}!",
            "flag": user.get('flag', 'No flag found for this user.')
        }), 200
    else:
        return jsonify({"status": "fail", "message": "Invalid credentials"}), 401

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)