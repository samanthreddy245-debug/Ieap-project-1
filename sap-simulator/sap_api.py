# sap_api.py
from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/api/stock')
def stock():
    return jsonify([
        {"item": "Laptop", "qty": 50},
        {"item": "Mouse", "qty": 200},
        {"item": "Monitor", "qty": 30}
    ])

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=6000)
