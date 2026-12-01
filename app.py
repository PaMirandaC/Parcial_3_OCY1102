from flask import Flask, request
from prometheus_flask_exporter import PrometheusMetrics

app = Flask(__name__)
metrics = PrometheusMetrics(app)   # expone /metrics

@app.route('/')
def index():
    # VULNERABILIDAD: entrada sin escapar
    user_input = request.args.get('input', '')
    return f'<h1>{user_input}</h1>'

if __name__ == "__main__":
    app.run()