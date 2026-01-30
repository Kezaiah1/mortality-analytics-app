"""
Authentication module for user login
"""
import streamlit as st
import hashlib
from datetime import datetime
try:
    from firebase.firebase_config import db
    from firebase_admin import firestore
    FIREBASE_AVAILABLE = True
except Exception as e:
    FIREBASE_AVAILABLE = False
    db = None
    # Don't show warning during import, only when needed

from config.config import FIREBASE_USERS_COLLECTION, DEFAULT_ADMIN_USER, DEFAULT_ADMIN_PASSWORD

def hash_password(password):
    """Hash password using SHA256"""
    return hashlib.sha256(password.encode()).hexdigest()

def initialize_default_user():
    """Initialize default admin user if not exists"""
    if not FIREBASE_AVAILABLE or db is None:
        # If Firebase is not available, use in-memory storage
        if 'users' not in st.session_state:
            st.session_state.users = {}
        if DEFAULT_ADMIN_USER not in st.session_state.users:
            st.session_state.users[DEFAULT_ADMIN_USER] = {
                'username': DEFAULT_ADMIN_USER,
                'password': hash_password(DEFAULT_ADMIN_PASSWORD),
                'created_at': datetime.now().isoformat()
            }
        return
    
    try:
        users_ref = db.collection(FIREBASE_USERS_COLLECTION)
        admin_doc = users_ref.document(DEFAULT_ADMIN_USER).get()
        
        if not admin_doc.exists:
            users_ref.document(DEFAULT_ADMIN_USER).set({
                'username': DEFAULT_ADMIN_USER,
                'password': hash_password(DEFAULT_ADMIN_PASSWORD),
                'created_at': firestore.SERVER_TIMESTAMP
            })
    except Exception as e:
        # Fallback to in-memory storage if Firebase fails
        if 'users' not in st.session_state:
            st.session_state.users = {}
        if DEFAULT_ADMIN_USER not in st.session_state.users:
            st.session_state.users[DEFAULT_ADMIN_USER] = {
                'username': DEFAULT_ADMIN_USER,
                'password': hash_password(DEFAULT_ADMIN_PASSWORD),
                'created_at': datetime.now().isoformat()
            }

def verify_user(username, password):
    """Verify user credentials"""
    hashed_password = hash_password(password)
    
    # Try Firebase first if available
    if FIREBASE_AVAILABLE and db is not None:
        try:
            users_ref = db.collection(FIREBASE_USERS_COLLECTION)
            user_doc = users_ref.document(username).get()
            
            if user_doc.exists:
                user_data = user_doc.to_dict()
                if user_data.get('password') == hashed_password:
                    return True
        except Exception as e:
            # Firebase failed, fall through to in-memory storage
            pass
    
    # Try in-memory storage (fallback)
    if 'users' in st.session_state and username in st.session_state.users:
        user_data = st.session_state.users[username]
        if user_data.get('password') == hashed_password:
            return True
    
    return False

def login_page():
    """Display login page and handle authentication"""
    st.title("🔐 Login - Mortality Analytics System")
    st.markdown("---")
    
    # Initialize default user
    initialize_default_user()
    
    # Check if already logged in
    if 'authenticated' in st.session_state and st.session_state.authenticated:
        return True
    
    # Login form
    with st.form("login_form"):
        username = st.text_input("Username", placeholder="Enter your username")
        password = st.text_input("Password", type="password", placeholder="Enter your password")
        submit_button = st.form_submit_button("Login", use_container_width=True)
        
        if submit_button:
            if username and password:
                if verify_user(username, password):
                    st.session_state.authenticated = True
                    st.session_state.username = username
                    st.success("Login successful! Redirecting...")
                    st.rerun()
                else:
                    st.error("Invalid username or password")
            else:
                st.warning("Please enter both username and password")
    
    # Default credentials info
    st.info("💡 Default credentials: Username: `admin`, Password: `admin123`")
    
    return st.session_state.get('authenticated', False)

def logout():
    """Logout user"""
    if 'authenticated' in st.session_state:
        st.session_state.authenticated = False
    if 'username' in st.session_state:
        del st.session_state.username
    st.rerun()
