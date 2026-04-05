from flask import Flask, render_template, request, jsonify
import random
import math
from datetime import datetime, timedelta

app = Flask(__name__)

def generate_forecast_data(location="hub_1", weather="sunny", traffic=50, ports=10):
    hours = list(range(24))
    base_loads = [
        18, 15, 12, 10, 9, 11, 16, 28, 42, 55,
        62, 65, 60, 58, 61, 67, 72, 78, 74, 65,
        55, 45, 35, 25
    ]
    weather_mult = {"sunny": 1.0, "cloudy": 1.15, "rainy": 1.3}
    traffic_mult = 0.7 + (traffic / 100) * 0.8
    port_mult = ports / 10
    mult = weather_mult.get(weather, 1.0) * traffic_mult * port_mult

    predicted = [round(b * mult + random.uniform(-2, 2), 1) for b in base_loads]
    actual = [round(p + random.uniform(-5, 5), 1) for p in predicted]

    peak_hour = predicted.index(max(predicted))
    peak_time = f"{peak_hour:02d}:00"
    max_kwh = max(predicted)
    confidence = round(random.uniform(88, 97), 1)

    status_vals = [p * mult for p in base_loads]
    max_val = max(status_vals)
    status = "normal" if max_val < 60 else ("high" if max_val < 80 else "critical")

    return {
        "hours": [f"{h:02d}:00" for h in hours],
        "predicted": predicted,
        "actual": actual,
        "peak_time": peak_time,
        "max_kwh": round(max_kwh, 1),
        "confidence": confidence,
        "status": status,
        "location": location,
        "weather": weather,
        "traffic": traffic,
        "ports": ports
    }

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@app.route("/predict")
def predict():
    return render_template("predict.html")

@app.route("/api/forecast", methods=["POST"])
def forecast():
    data = request.get_json()
    location = data.get("location", "hub_1")
    weather = data.get("weather", "sunny")
    traffic = int(data.get("traffic", 50))
    ports = int(data.get("ports", 10))
    result = generate_forecast_data(location, weather, traffic, ports)
    return jsonify(result)

@app.route("/api/dashboard-data", methods=["GET"])
def dashboard_data():
    result = generate_forecast_data()
    return jsonify(result)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
    
