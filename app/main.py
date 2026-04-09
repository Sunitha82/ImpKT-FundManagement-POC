from flask import Flask, jsonify

app = Flask(__name__)

@app.get("/")
def hello():
    return jsonify(message="Hello World")

@app.get("/goodbye")
def goodbye():
    return jsonify(message="Goodbye")

@app.get("/health")
def health():
    return jsonify(status="healthy")