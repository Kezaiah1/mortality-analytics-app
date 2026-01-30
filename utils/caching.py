"""
Caching utilities for performance optimization
"""
import streamlit as st
import pandas as pd
import numpy as np
from functools import wraps
import hashlib
import pickle

def cache_dataframe(func):
    """Cache DataFrame operations"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        # Create cache key from function name and arguments
        cache_key = f"{func.__name__}_{hash(str(args) + str(kwargs))}"
        
        # Check cache
        if cache_key in st.session_state:
            return st.session_state[cache_key]
        
        # Compute result
        result = func(*args, **kwargs)
        
        # Store in cache (limit cache size)
        if len(st.session_state) < 50:  # Limit to 50 cached items
            st.session_state[cache_key] = result
        
        return result
    
    return wrapper

@st.cache_data(ttl=3600)  # Cache for 1 hour
def cached_validation(df):
    """Cache validation results"""
    from utils.data_preprocessing import validate_data
    return validate_data(df)

@st.cache_data(ttl=3600)
def cached_quality_report(df):
    """Cache quality report"""
    from utils.data_preprocessing import get_data_quality_report
    return get_data_quality_report(df)

@st.cache_data(ttl=3600)
def cached_preprocessing(df, **kwargs):
    """Cache preprocessing results"""
    from utils.data_preprocessing import preprocess_data
    return preprocess_data(df, **kwargs)

@st.cache_data(ttl=3600)
def cached_predictions(model, data):
    """Cache model predictions"""
    return model.predict(data)

def clear_cache():
    """Clear all cached data"""
    st.cache_data.clear()
