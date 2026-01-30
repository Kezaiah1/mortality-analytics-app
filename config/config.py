"""
Configuration file for Mortality Analytics System
"""
import os

# Data paths
DATA_RAW_DIR = os.path.join("data", "raw")
DATA_PROCESSED_DIR = os.path.join("data", "processed")
MODELS_DIR = "models"

# Model parameters
DEFAULT_ANN_LAYERS = 2
DEFAULT_ANN_NEURONS = [64, 32]
DEFAULT_LEARNING_RATE = 0.001
DEFAULT_EPOCHS = 100
DEFAULT_BATCH_SIZE = 32
DEFAULT_VALIDATION_SPLIT = 0.2

# Data columns expected
EXPECTED_COLUMNS = ['Year', 'Age_Group', 'Sex', 'Deaths', 'Population', 'Mortality_Rate']
REQUIRED_COLUMNS = ['Year', 'Age_Group', 'Sex', 'Deaths', 'Population']

# Firebase collections
FIREBASE_USERS_COLLECTION = "users"
FIREBASE_DATASETS_COLLECTION = "datasets"
FIREBASE_MODELS_COLLECTION = "models"
FIREBASE_FORECASTS_COLLECTION = "forecasts"

# Authentication
DEFAULT_ADMIN_USER = "admin"
DEFAULT_ADMIN_PASSWORD = "admin123"  # Should be hashed in production

# Visualization
CHART_COLORS = {
    'primary': '#1f77b4',
    'secondary': '#ff7f0e',
    'success': '#2ca02c',
    'danger': '#d62728',
    'warning': '#ffbb78',
    'info': '#17becf'
}
