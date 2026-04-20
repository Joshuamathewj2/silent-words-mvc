"""
launcher.py  –  Lightweight Flask server
Exposes POST /start-recognition that launches Application.py as a subprocess.
Run with:  python launcher.py
"""

import os
import subprocess
import sys
import mysql.connector
from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)   # allow requests from the React frontend on any port

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
APPLICATION_PY = os.path.join(BASE_DIR, "run_app.py")

# MySQL Configuration (Adjust if your Workbench credentials differ)
db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': 'Joshua@123',   # must be correct
    'database': 'login_db',
    'port': 3306
}

@app.route("/login", methods=["POST"])
def login():
    data = request.json
    username = data.get("username")
    password = data.get("password")

    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor(dictionary=True)
        
        query = "SELECT * FROM users WHERE username=%s AND password=%s"
        cursor.execute(query, (username, password))
        user = cursor.fetchone()
        
        cursor.close()
        conn.close()

        if user:
            return jsonify({"status": "success", "user": {"id": user['id'], "username": user['username']}}), 200
        else:
            return jsonify({"status": "fail", "message": "Invalid username or password"}), 401

    except mysql.connector.Error as e:
        print(f"[launcher] MySQL Error: {e}")
        return jsonify({"status": "error", "message": "Database connection failed"}), 500

@app.route("/start-recognition", methods=["POST"])
def start_recognition():
    try:
        # Launch Application.py with the same Python interpreter that is
        # running this launcher so the venv packages are available.
        subprocess.Popen(
            [sys.executable, APPLICATION_PY],
            cwd=BASE_DIR,
            # Detach from this process so closing the launcher won't kill it
            creationflags=subprocess.CREATE_NEW_PROCESS_GROUP if sys.platform == "win32" else 0
        )
        print("[launcher] Application.py launched successfully.")
        return jsonify({"status": "launched"}), 200
    except Exception as e:
        print(f"[launcher] ERROR: {e}")
        return jsonify({"status": "error", "message": str(e)}), 500

if __name__ == "__main__":
    print("[launcher] Starting launcher server on http://localhost:5000")
    app.run(port=5000, debug=False)
