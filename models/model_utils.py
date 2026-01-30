"""
Model utility functions for evaluation metrics
"""
import numpy as np
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score

def calculate_rmse(actual, predicted):
    """Calculate Root Mean Squared Error"""
    return np.sqrt(mean_squared_error(actual, predicted))

def calculate_mae(actual, predicted):
    """Calculate Mean Absolute Error"""
    return mean_absolute_error(actual, predicted)

def calculate_r2(actual, predicted):
    """Calculate R-squared score"""
    return r2_score(actual, predicted)

def calculate_mape(actual, predicted):
    """Calculate Mean Absolute Percentage Error"""
    # Avoid division by zero
    mask = actual != 0
    if mask.sum() == 0:
        return np.inf
    return np.mean(np.abs((actual[mask] - predicted[mask]) / actual[mask])) * 100

def calculate_all_metrics(actual, predicted):
    """Calculate all evaluation metrics"""
    metrics = {
        'RMSE': calculate_rmse(actual, predicted),
        'MAE': calculate_mae(actual, predicted),
        'R²': calculate_r2(actual, predicted),
        'MAPE': calculate_mape(actual, predicted)
    }
    return metrics
