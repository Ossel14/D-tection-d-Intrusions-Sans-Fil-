from flask import Flask, request, jsonify
import joblib

app = Flask(__name__)
model = joblib.load("wifi_model.pkl")
features = joblib.load("features.pkl")

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json
    feature_values = [[data[f] for f in features]]
    prediction = model.predict(feature_values)[0]
    confidence = round(float(max(model.predict_proba(feature_values)[0])), 2)
    return jsonify({
        "label": prediction,
        "confidence": confidence
    })

if __name__ == "__main__":
    app.run(port=5000)