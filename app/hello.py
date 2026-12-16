"""A tiny Flask app for the Cloud & DevOps internship. Run: python app/hello.py"""
import os
from flask import Flask, jsonify
app = Flask(__name__)

@app.get("/")
def home():
    return "Hello from CareerByteCode Cloud & DevOps internship"

@app.get("/health")
def health():
    return jsonify(status="ok", version=os.environ.get("APP_VERSION", "dev"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "8000")))
