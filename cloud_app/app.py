from flask import Flask, jsonify, request
from flask_cors import CORS
import mysql.connector
import os

app = Flask(__name__)
CORS(app)  # Allows the HTML Frontend to talk to this API

db_config = {
    'host': 'localhost',
    'user': 'cloud_user',
    'password': 'password123',
    'database': 'cloud_monitor'
}


@app.route('/health')
def health():
    # Hardware Metric Logic
    stream = os.popen("free -m | awk 'NR==2{print $3}'")
    ram_used = stream.read().strip()

    # Persistence Logic (MySQL)
    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor()
        cursor.execute("INSERT INTO access_logs (user_ip) VALUES ('127.0.0.1')")
        conn.commit()
        cursor.close()
        conn.close()
        db_status = "Log Saved"
    except Exception as e:
        db_status = f"DB Error: {str(e)}"

    return jsonify({
        "resource": "RAM",
        "usage": f"{ram_used} MB",
        "db_status": db_status
    })


@app.route('/add_log', methods=['POST'])
def add_log():
    data = request.json
    msg = data.get('message')

    # Persistence Logic
    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor()
        query = "INSERT INTO access_logs (user_ip, status_message) VALUES (%s, %s)"
        cursor.execute(query, (request.remote_addr, msg))
        conn.commit()
        cursor.close()
        conn.close()
        return jsonify({"status": "Success", "received": msg})
    except Exception as e:
        return jsonify({"status": "Error", "error": str(e)}), 500


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
