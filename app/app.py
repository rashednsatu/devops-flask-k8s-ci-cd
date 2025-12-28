from flask import Flask
import socket
import os

app = Flask(__name__)

@app.route("/")
def home():
    return {
        "message": "Hello from DevOps CI/CD Pipeline 🚀",
        "hostname": socket.gethostname(),
        "version": os.getenv("APP_VERSION", "v1")
    }

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
