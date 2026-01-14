from flask import Flask, jsonify
import requests
import os

app = Flask(__name__)

# Allow configurable WatchYourLAN URL
WYL_URL = os.getenv('WYL_URL', 'http://localhost:8840')

@app.route('/stats')
def stats():
    try:
        response = requests.get(f'{WYL_URL}/api/all', timeout=5)
        devices = response.json()

        online = sum(1 for d in devices if d.get('Now') == 1)
        known = sum(1 for d in devices if d.get('Known') == 1)
        total = len(devices)

        return jsonify({
            'online': online,
            'known': known,
            'unknown': total - known,
            'total': total,
            'offline': total - online
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/health')
def health():
    return 'OK'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
