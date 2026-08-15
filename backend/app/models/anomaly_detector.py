import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler
import joblib
import os

class AnomalyDetector:
    def __init__(self):
        self.model = IsolationForest(
            n_estimators=100,
            max_samples='auto',
            contamination=0.1,
            random_state=42
        )
        self.scaler = StandardScaler()
        self.is_trained = False
        self.score_min = 0.0
        self.score_max = 1.0

    def train(self, X: np.ndarray):
        """Train the anomaly detection model"""
        X_scaled = self.scaler.fit_transform(X)
        self.model.fit(X_scaled)
        raw_scores = -self.model.score_samples(X_scaled)
        self.score_min = float(np.percentile(raw_scores, 1))
        self.score_max = float(np.percentile(raw_scores, 99))
        self.is_trained = True
        return self
    
    def detect_anomaly(self, features: dict) -> float:
        """Return an anomaly score between 0 (normal) and 1 (highly anomalous)"""
        if not self.is_trained:
            # If not trained, return a random score (for demo purposes)
            return np.random.uniform(0, 1)
            
        # Convert features to array in the correct order
        feature_order = [
            'request_count', 
            'login_attempts', 
            'unique_pages', 
            'is_weekend', 
            'hour_of_day'
        ]
        X = np.array([[float(features[key]) for key in feature_order]])

        X_scaled = self.scaler.transform(X)

        # score_samples is higher for normal points, so negate it
        raw_score = float(-self.model.score_samples(X_scaled)[0])
        span = self.score_max - self.score_min
        if span <= 0:
            return 0.0
        return float(np.clip((raw_score - self.score_min) / span, 0.0, 1.0))
    
    def save_model(self, path: str):
        """Save the trained model and scaler"""
        directory = os.path.dirname(path)
        if directory:
            os.makedirs(directory, exist_ok=True)
        joblib.dump({
            'model': self.model,
            'scaler': self.scaler,
            'score_min': self.score_min,
            'score_max': self.score_max
        }, path)
    
    def load_model(self, path: str):
        """Load a trained model and scaler"""
        data = joblib.load(path)
        self.model = data['model']
        self.scaler = data['scaler']
        self.score_min = data.get('score_min', 0.0)
        self.score_max = data.get('score_max', 1.0)
        self.is_trained = True
        return self

# Training data representing normal (non-suspicious) traffic
def generate_training_data(n_samples=1000):
    rng = np.random.default_rng(42)
    X = np.column_stack([
        rng.integers(1, 21, n_samples),  # request_count
        rng.binomial(1, 0.3, n_samples),  # login_attempts
        rng.integers(1, 4, n_samples),  # unique_pages
        rng.integers(0, 2, n_samples),  # is_weekend
        rng.integers(0, 24, n_samples)  # hour_of_day
    ])
    return X

# Train and save the model if this file is run directly
if __name__ == "__main__":
    detector = AnomalyDetector()
    X_train = generate_training_data()
    detector.train(X_train)
    detector.save_model("anomaly_detector.joblib")