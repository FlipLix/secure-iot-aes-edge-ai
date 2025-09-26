"""
Lightweight Edge-AI intrusion detector for IoT sensor streams.

Uses Isolation Forest — a tree-based anomaly detection algorithm that's
small enough to deploy on edge devices (no GPU, low memory footprint).
Trained on a baseline of "normal" sensor readings; flags inputs that
diverge from that distribution as potential intrusions.

This is an undergraduate implementation focused on demonstrating the
approach rather than production-grade performance.
"""

import os
import pickle
import numpy as np
from sklearn.ensemble import IsolationForest


MODEL_PATH = os.path.join(os.path.dirname(__file__), "model.pkl")

# Feature order matters — keep consistent with training
FEATURES = ["temperature", "humidity", "gas_level"]


class IntrusionDetector:
    """
    Anomaly-based intrusion detection for IoT sensor data.

    A reading is flagged as anomalous if its sensor values deviate
    significantly from the trained "normal" baseline.
    """

    def __init__(self, model_path=MODEL_PATH):
        self.model_path = model_path
        self.model = self._load_or_train()

    def _load_or_train(self):
        """Load saved model or train a new one on synthetic baseline data."""
        if os.path.exists(self.model_path):
            with open(self.model_path, "rb") as f:
                return pickle.load(f)

        # Train on synthetic "normal" sensor data
        # Real deployment would use historical readings from the device
        rng = np.random.default_rng(seed=42)
        n_samples = 1000

        normal_temp = rng.normal(28, 4, n_samples)       # 20–36 °C typical
        normal_humidity = rng.normal(65, 10, n_samples)  # 45–85 % typical
        normal_gas = rng.normal(250, 60, n_samples)      # 130–370 typical

        X = np.column_stack([normal_temp, normal_humidity, normal_gas])

        model = IsolationForest(
            n_estimators=100,
            contamination=0.05,  # expect ~5% outliers in real streams
            random_state=42
        )
        model.fit(X)

        with open(self.model_path, "wb") as f:
            pickle.dump(model, f)

        return model

    def predict(self, reading: dict):
        """
        Returns (is_anomaly: bool, anomaly_score: float).
        Lower score = more anomalous.
        """
        try:
            x = np.array([[reading[f] for f in FEATURES]])
        except KeyError as e:
            raise ValueError(f"Missing required feature: {e}")

        prediction = self.model.predict(x)[0]   # 1 = normal, -1 = anomaly
        score = self.model.decision_function(x)[0]
        return (prediction == -1, score)


if __name__ == "__main__":
    detector = IntrusionDetector()

    # Quick test
    normal_reading = {"temperature": 28, "humidity": 65, "gas_level": 250}
    anomaly_reading = {"temperature": 95, "humidity": 12, "gas_level": 980}

    for label, r in [("Normal", normal_reading), ("Anomaly", anomaly_reading)]:
        is_anom, score = detector.predict(r)
        print(f"{label}: anomaly={is_anom}, score={score:.3f}")
