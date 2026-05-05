import numpy as np
from sklearn.linear_model import LinearRegression
from datetime import datetime
from typing import List

class ProductionPredictor:
    def __init__(self):
        self.model = LinearRegression()
        self.is_trained = False

    def train(self, data: List[dict]):
        # Expect data list of dicts with keys: timestamp, production_rate
        X = np.array([self._timestamp_to_float(d["timestamp"]) for d in data]).reshape(-1, 1)
        y = np.array([d["production_rate"] for d in data])
        self.model.fit(X, y)
        self.is_trained = True

    def predict(self, timestamp: datetime) -> float:
        if not self.is_trained:
            raise RuntimeError("Model not trained")
        X = np.array([[self._timestamp_to_float(timestamp)]])
        return float(self.model.predict(X)[0])

    @staticmethod
    def _timestamp_to_float(ts: datetime) -> float:
        return ts.timestamp()
