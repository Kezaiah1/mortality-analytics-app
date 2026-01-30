# Installation Guide

## Quick Fix for Plotly Error

If you're seeing `ModuleNotFoundError: No module named 'plotly'`, follow these steps:

### Option 1: Using the setup script (Recommended)

```bash
.\setup.bat
```

### Option 2: Manual installation

```bash
# Activate virtual environment (if using one)
.\venv\Scripts\activate

# Install all dependencies
pip install -r requirements.txt

# Or install plotly specifically
pip install plotly==5.22.0
```

### Option 3: Install only missing packages

```bash
pip install plotly
```

## Firebase Authentication Setup

The system now supports both Firebase and in-memory authentication:

### Without Firebase (In-Memory Storage)

- The system will automatically use in-memory storage if Firebase is not configured
- Default credentials: `admin` / `admin123`
- Users are stored in session state (will reset on app restart)

### With Firebase (Persistent Storage)

1. Go to [Firebase Console](https://console.firebase.google.com/)
2. Create or select your project
3. Enable **Firestore Database**:
   - Go to Firestore Database
   - Click "Create database"
   - Start in test mode (or production mode with rules)
4. Get your service account key:
   - Go to Project Settings > Service Accounts
   - Click "Generate new private key"
   - Save the JSON file as `firebase/serviceAccountKey.json`
5. The system will automatically use Firebase for authentication

## Running the Application

After installing dependencies:

```bash
streamlit run app.py
```

The application will be available at `http://localhost:8501`

## Troubleshooting

### Plotly not found

- Make sure you're in the correct virtual environment
- Run `pip install plotly` explicitly
- Check that `plotly` is in `requirements.txt` (it should be)

### Firebase errors

- The system will automatically fall back to in-memory storage
- Check that `firebase/serviceAccountKey.json` exists and is valid
- Verify Firestore is enabled in your Firebase project

### Authentication not working

- Default credentials: username: `admin`, password: `admin123`
- Clear browser cache/cookies and try again
- Restart the Streamlit app
