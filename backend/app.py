from flask import Flask, jsonify
from flask_cors import CORS
from datetime import datetime

app = Flask(__name__)

CORS(app)

@app.route("/api/info")
def info():

    return jsonify({

        "application": "DevOps Full Stack Project",

        "version": "1.0.0",

        "environment": "Production",

        "status": "Healthy",

        "timestamp": datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

    })


@app.route("/health")
def health():

    return jsonify({

        "status": "UP"

    })


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000
    )
