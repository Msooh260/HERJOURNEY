from flask import Flask, request, jsonify
from flask_cors import CORS
import pymysql
import hashlib

app = Flask(__name__)
CORS(app)  # ✅ Allow requests from frontend

# MySQL Connection
connection = pymysql.connect(
    host="localhost",
    user="root",        # your MySQL username
    password="1234",    # your MySQL password
    database="herjourney",
    cursorclass=pymysql.cursors.DictCursor
)

# Helper: hash password
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# Test route
@app.route("/")
def home():
    return "HerJourney backend running!"

# Register
@app.route("/api/register", methods=["POST"])
def register():
    data = request.json
    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return jsonify({"error": "Email and password required"}), 400

    try:
        with connection.cursor() as cursor:
            cursor.execute(
                "INSERT INTO users (email, password) VALUES (%s, %s)",
                (email, hash_password(password))
            )
            connection.commit()
        return jsonify({"message": "User registered successfully"}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 400

# Login
@app.route("/api/login", methods=["POST"])
def login():
    data = request.json
    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return jsonify({"error": "Email and password required"}), 400

    try:
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT * FROM users WHERE email=%s AND password=%s",
                (email, hash_password(password))
            )
            user = cursor.fetchone()
            if user:
                return jsonify({"message": "Login successful", "token": "demo-token-123"})
            else:
                return jsonify({"error": "Invalid credentials"}), 401
    except Exception as e:
        return jsonify({"error": str(e)}), 400

# Demo account
@app.route("/api/demo", methods=["GET"])
def demo():
    return jsonify({"message": "Logged in as demo user", "token": "demo-token-123"})

if __name__ == "__main__":
    app.run(debug=True)
    