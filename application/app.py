from flask import Flask, jsonify
from prometheus_client import Counter, generate_latest

app = Flask(__name__)

REQUEST_COUNT = Counter(
  'app_requests_total',
  'Total application requests'
)

@app.route('/')
def home():
  REQUEST_COUNT.inc()
  return jsonify({
      "message": "SRE Demo Application Running",
      "status": "Healthy"
    })
@app.route('/health')
def health():
    return jsonify({"status": "UP"}), 200

@app.route('/metrics')
def metrics():
    return generate_latest(), 200, {
        "Content-Type": "text/plain; version=0.0.4"
    }
if __name__ == '__main__':
    app.run(host='0.0.0.0',
port=5001)
