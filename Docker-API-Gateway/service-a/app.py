from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify({
        "message": "Service A is working"
    })


@app.route("/info")
def info():
    return jsonify({
        "service": "Service A",
        "status": "running",
        "message": "Hello from Microservice A!"
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)