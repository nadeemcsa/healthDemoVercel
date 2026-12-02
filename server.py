
# server.py

if __name__ == "__main__":
    # Start local server here
    pass

from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({"message": "Python server is running on Vercel"})

def get_status():
    return {
        "status": "success",
        "message": "Python REST API is running"
    }


def process_request(data):
    return {
        "status": "success",
        "received_data": data
    }
