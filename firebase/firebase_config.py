import firebase_admin
from firebase_admin import credentials, firestore
import os

# Initialize Firebase only if service account key exists
db = None
try:
    service_account_path = "firebase/serviceAccountKey.json"
    if os.path.exists(service_account_path):
        try:
            # Check if app already initialized
            firebase_admin.get_app()
            # App already exists, just get the client
            db = firestore.client()
        except ValueError:
            # App doesn't exist, initialize it
            cred = credentials.Certificate(service_account_path)
            firebase_admin.initialize_app(cred)
            db = firestore.client()
    else:
        # Service account key not found - will use in-memory storage
        db = None
except Exception as e:
    # Firebase initialization failed - will use in-memory storage
    db = None