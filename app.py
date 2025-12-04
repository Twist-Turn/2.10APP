
from flask import Flask, render_template, jsonify, request
import os, time
from data.generate_synthetic import SyntheticDataGenerator
from utils.alerts import generate_alerts
from models.aggregator import MultimodalAggregator
from utils.risk_scoring import compute_risk_scores

app = Flask(__name__)
gen = SyntheticDataGenerator(seed=123)
agg = MultimodalAggregator()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/data')
def api_data():
    # return time-series and aggregated snapshots
    locations = gen.get_locations()
    history = gen.get_history(n=120)
    latest = gen.get_latest(n=200)
    aggregated = agg.aggregate_batch(latest)
    risk = compute_risk_scores(aggregated, None)  # RL omitted here for simplicity
    return jsonify({
        'timestamp': int(time.time()),
        'locations': locations,
        'latest': latest,
        'history': history,
        'aggregated': aggregated.to_dict(orient='records') if hasattr(aggregated,'to_dict') else {},
        'risk': risk
    })

@app.route('/api/alerts', methods=['GET','POST'])
def api_alerts():
    if request.method=='POST':
        body = request.json or {}
        return jsonify({'status':'received','body': body}), 201
    return jsonify(generate_alerts())

if __name__=='__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT',5001)), debug=True)
