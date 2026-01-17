# backend/app/models/anomaly_detector.py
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
        
    def train(self, X: np.ndarray):
        """Train the anomaly detection model"""
        X_scaled = self.scaler.fit_transform(X)
        self.model.fit(X_scaled)
        self.is_trained = True
        return self
    
    def detect_anomaly(self, features: dict) -> float:
        """Detect if the given features are anomalous"""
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
        X = np.array([[features[key] for key in feature_order]])
        
        # Scale features
        X_scaled = self.scaler.transform(X)
        
        # Get anomaly score (the lower, the more anomalous)
        score = -self.model.score_samples(X_scaled)  # Convert to positive (higher = more anomalous)
        return float(score[0])
    
    def save_model(self, path: str):
        """Save the trained model and scaler"""
        os.makedirs(os.path.dirname(path), exist_ok=True)
        joblib.dump({
            'model': self.model,
            'scaler': self.scaler
        }, path)
    
    def load_model(self, path: str):
        """Load a trained model and scaler"""
        data = joblib.load(path)
        self.model = data['model']
        self.scaler = data['scaler']
        self.is_trained = True
        return self

# Generate some training data for the demo
def generate_training_data(n_samples=1000):
    np.random.seed(42)
    X = np.column_stack([
        np.random.poisson(5, n_samples),  # request_count
        np.random.poisson(0.2, n_samples),  # login_attempts
        np.random.randint(1, 6, n_samples),  # unique_pages
        np.random.randint(0, 2, n_samples),  # is_weekend
        np.random.randint(0, 24, n_samples)  # hour_of_day
    ])
    return X

# Train and save the model if this file is run directly
if __name__ == "__main__":
    detector = AnomalyDetector()
    X_train = generate_training_data()
    detector.train(X_train)
    detector.save_model("anomaly_detector.joblib")