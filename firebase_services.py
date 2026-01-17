# backend/app/services/firebase_services.py
import firebase_admin
from firebase_admin import credentials, firestore, messaging
from typing import Dict, List, Optional
import json
import os
from datetime import datetime

class FirebaseService:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(FirebaseService, cls).__new__(cls)
            cls._initialized = False
        return cls._instance

    def __init__(self):
        if not self._initialized:
            # Initialize Firebase Admin SDK
            try:
                # Try to get the Firebase credentials from environment variable
                cred_json = os.getenv('FIREBASE_CREDENTIALS_JSON')
                if cred_json:
                    cred_dict = json.loads(cred_json)
                    cred = credentials.Certificate(cred_dict)
                else:
                    # Fallback to service account key file
                    cred = credentials.Certificate('firebase-credentials.json')
                
                firebase_admin.initialize_app(cred)
                self.db = firestore.client()
                self._initialized = True
            except Exception as e:
                print(f"Error initializing Firebase: {e}")
                raise

    def save_activity_log(self, log_data: Dict) -> str:
        """Save activity log to Firestore"""
        try:
            doc_ref = self.db.collection('activity_logs').document()
            log_data['timestamp'] = firestore.SERVER_TIMESTAMP
            doc_ref.set(log_data)
            return doc_ref.id
        except Exception as e:
            print(f"Error saving activity log: {e}")
            return ""

    def get_recent_logs(self, limit: int = 50) -> List[Dict]:
        """Get recent activity logs"""
        try:
            logs_ref = self.db.collection('activity_logs')
            logs = logs_ref.order_by('timestamp', direction='DESCENDING').limit(limit).stream()
            return [log.to_dict() | {'id': log.id} for log in logs]
        except Exception as e:
            print(f"Error fetching logs: {e}")
            return []

    def send_alert_notification(self, title: str, body: str, data: Optional[Dict] = None, token: Optional[str] = None):
        """Send a push notification alert"""
        try:
            message = messaging.Message(
                notification=messaging.Notification(
                    title=title,
                    body=body
                ),
                data=data or {},
                token=token  # You can send to a specific device token
            )
            response = messaging.send(message)
            return response
        except Exception as e:
            print(f"Error sending notification: {e}")
            return None

    def get_risk_stats(self) -> Dict:
        """Get risk statistics from the database"""
        try:
            # Get counts for different risk levels
            high_risk = self.db.collection('activity_logs')\
                .where('risk_level', '==', 'High').count().get()[0][0].value
            medium_risk = self.db.collection('activity_logs')\
                .where('risk_level', '==', 'Medium').count().get()[0][0].value
            low_risk = self.db.collection('activity_logs')\
                .where('risk_level', '==', 'Low').count().get()[0][0].value

            return {
                'high_risk': high_risk,
                'medium_risk': medium_risk,
                'low_risk': low_risk,
                'total': high_risk + medium_risk + low_risk
            }
        except Exception as e:
            print(f"Error getting risk stats: {e}")
            return {'high_risk': 0, 'medium_risk': 0, 'low_risk': 0, 'total': 0}

# Singleton instance
firebase_service = FirebaseService()