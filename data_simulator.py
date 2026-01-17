# backend/app/services/data_simulator.py
import random
import datetime
import numpy as np
from typing import Dict, List
from ..models.anomaly_detector import AnomalyDetector

class DataSimulator:
    def __init__(self):
        self.anomaly_detector = AnomalyDetector()
        self.ips = [f"192.168.1.{i}" for i in range(1, 10)]
        self.users = [f"user{i}@example.com" for i in range(1, 6)]
        self.pages = ["/", "/login", "/dashboard", "/profile", "/settings"]
        self.user_agents = [
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)",
            "Mozilla/5.0 (iPhone; CPU iPhone OS 15_0 like Mac OS X)",
        ]
        
    def generate_ip(self) -> str:
        # 5% chance to generate a suspicious IP
        if random.random() < 0.05:
            return f"45.67.{random.randint(0,255)}.{random.randint(0,255)}"
        return random.choice(self.ips)
    
    def generate_activity(self) -> Dict:
        is_suspicious = random.random() < 0.1  # 10% chance of suspicious activity
        timestamp = datetime.datetime.now().isoformat()
        ip = self.generate_ip()
        
        if is_suspicious:
            # Generate suspicious patterns
            request_count = random.randint(50, 200)  # High request count
            login_attempts = random.randint(3, 10)   # Multiple failed logins
            user_agent = random.choice(self.user_agents)
            page_visits = random.choices(self.pages, k=random.randint(5, 10))
        else:
            # Generate normal patterns
            request_count = random.randint(1, 20)
            login_attempts = 1 if random.random() < 0.3 else 0
            user_agent = random.choice(self.user_agents)
            page_visits = random.choices(self.pages, k=random.randint(1, 3))
        
        # Generate features for ML model
        features = {
            "request_count": request_count,
            "login_attempts": login_attempts,
            "unique_pages": len(set(page_visits)),
            "is_weekend": datetime.datetime.now().weekday() >= 5,
            "hour_of_day": datetime.datetime.now().hour,
        }
        
        # Get anomaly score and risk level
        anomaly_score = self.anomaly_detector.detect_anomaly(features)
        risk_level = self._get_risk_level(anomaly_score)
        
        return {
            "timestamp": timestamp,
            "ip": ip,
            "user_agent": user_agent,
            "request_count": request_count,
            "login_attempts": login_attempts,
            "page_visits": page_visits,
            "is_suspicious": is_suspicious,
            "anomaly_score": float(anomaly_score),
            "risk_level": risk_level,
            "features": features
        }
    
    def _get_risk_level(self, score: float) -> str:
        if score < 0.3:
            return "Low"
        elif score < 0.7:
            return "Medium"
        else:
            return "High"