from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.route('/health')
def health():
    return jsonify({"status": "healthy"}), 200

@app.route('/auth')
def auth():
    db_url = os.environ.get("DB_URL", "unknown")
    return jsonify({"service": "auth-service", "db": db_url}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)