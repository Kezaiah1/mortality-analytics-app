"""
Data preprocessing utilities for mortality data
"""
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.impute import SimpleImputer
import streamlit as st
from config.config import EXPECTED_COLUMNS, REQUIRED_COLUMNS

def load_data(file):
    """Load data from CSV or Excel file"""
    try:
        if file.name.endswith('.csv'):
            df = pd.read_csv(file)
        elif file.name.endswith('.xlsx') or file.name.endswith('.xls'):
            df = pd.read_excel(file)
        else:
            raise ValueError("Unsupported file format. Please upload CSV or Excel file.")
        return df
    except Exception as e:
        st.error(f"Error loading file: {str(e)}")
        return None

def validate_data(df):
    """Validate data structure and required columns"""
    errors = []
    warnings = []
    
    if df is None or df.empty:
        errors.append("DataFrame is empty or None")
        return errors, warnings
    
    # Check required columns
    missing_cols = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing_cols:
        errors.append(f"Missing required columns: {', '.join(missing_cols)}")
    
    # Check data types
    if 'Year' in df.columns:
        if not pd.api.types.is_numeric_dtype(df['Year']):
            errors.append("Column 'Year' must be numeric")
    
    if 'Deaths' in df.columns:
        if not pd.api.types.is_numeric_dtype(df['Deaths']):
            errors.append("Column 'Deaths' must be numeric")
    
    if 'Population' in df.columns:
        if not pd.api.types.is_numeric_dtype(df['Population']):
            errors.append("Column 'Population' must be numeric")
    
    # Check for negative values
    numeric_cols = ['Deaths', 'Population']
    for col in numeric_cols:
        if col in df.columns:
            if (df[col] < 0).any():
                warnings.append(f"Negative values found in '{col}' column")
    
    # Check for zero population
    if 'Population' in df.columns:
        if (df['Population'] == 0).any():
            warnings.append("Zero population values found")
    
    return errors, warnings

def calculate_mortality_rate(df):
    """Calculate mortality rate if not present"""
    if 'Mortality_Rate' not in df.columns:
        if 'Deaths' in df.columns and 'Population' in df.columns:
            # Avoid division by zero
            df['Mortality_Rate'] = df.apply(
                lambda row: row['Deaths'] / row['Population'] if row['Population'] > 0 else 0,
                axis=1
            )
    return df

def handle_missing_values(df, strategy='mean'):
    """Handle missing values in numeric columns"""
    df_processed = df.copy()
    
    numeric_cols = df_processed.select_dtypes(include=[np.number]).columns.tolist()
    
    if strategy == 'mean':
        imputer = SimpleImputer(strategy='mean')
    elif strategy == 'median':
        imputer = SimpleImputer(strategy='median')
    elif strategy == 'mode':
        imputer = SimpleImputer(strategy='most_frequent')
    else:
        imputer = SimpleImputer(strategy='constant', fill_value=0)
    
    if numeric_cols:
        df_processed[numeric_cols] = imputer.fit_transform(df_processed[numeric_cols])
    
    # Handle categorical missing values
    categorical_cols = df_processed.select_dtypes(include=['object']).columns.tolist()
    for col in categorical_cols:
        df_processed[col].fillna('Unknown', inplace=True)
    
    return df_processed

def detect_outliers(df, column, method='iqr'):
    """Detect outliers in a numeric column"""
    if column not in df.columns or not pd.api.types.is_numeric_dtype(df[column]):
        return []
    
    if method == 'iqr':
        Q1 = df[column].quantile(0.25)
        Q3 = df[column].quantile(0.75)
        IQR = Q3 - Q1
        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR
        outliers = df[(df[column] < lower_bound) | (df[column] > upper_bound)]
    elif method == 'zscore':
        z_scores = np.abs((df[column] - df[column].mean()) / df[column].std())
        outliers = df[z_scores > 3]
    else:
        return []
    
    return outliers.index.tolist()

def encode_categorical(df, columns=None):
    """Encode categorical variables"""
    df_encoded = df.copy()
    encoders = {}
    
    if columns is None:
        categorical_cols = df_encoded.select_dtypes(include=['object']).columns.tolist()
    else:
        categorical_cols = [col for col in columns if col in df_encoded.columns]
    
    for col in categorical_cols:
        le = LabelEncoder()
        df_encoded[col + '_encoded'] = le.fit_transform(df_encoded[col].astype(str))
        encoders[col] = le
    
    return df_encoded, encoders

def scale_features(df, columns=None, scaler=None):
    """Scale numeric features"""
    df_scaled = df.copy()
    
    if columns is None:
        numeric_cols = df_scaled.select_dtypes(include=[np.number]).columns.tolist()
        # Exclude target variable if present
        if 'Mortality_Rate' in numeric_cols:
            numeric_cols.remove('Mortality_Rate')
    else:
        numeric_cols = [col for col in columns if col in df_scaled.columns and pd.api.types.is_numeric_dtype(df_scaled[col])]
    
    if scaler is None:
        scaler = StandardScaler()
        df_scaled[numeric_cols] = scaler.fit_transform(df_scaled[numeric_cols])
    else:
        df_scaled[numeric_cols] = scaler.transform(df_scaled[numeric_cols])
    
    return df_scaled, scaler

def preprocess_data(df, handle_missing=True, missing_strategy='mean', 
                   encode_cat=True, scale_features_flag=True, remove_outliers=False):
    """Complete preprocessing pipeline"""
    df_processed = df.copy()
    
    # Calculate mortality rate if needed
    df_processed = calculate_mortality_rate(df_processed)
    
    # Handle missing values
    if handle_missing:
        df_processed = handle_missing_values(df_processed, strategy=missing_strategy)
    
    # Remove outliers if requested
    if remove_outliers and 'Mortality_Rate' in df_processed.columns:
        outlier_indices = detect_outliers(df_processed, 'Mortality_Rate')
        if outlier_indices:
            df_processed = df_processed.drop(index=outlier_indices)
    
    # Encode categorical variables
    encoders = {}
    if encode_cat:
        df_processed, encoders = encode_categorical(df_processed)
    
    # Scale features
    scaler = None
    if scale_features_flag:
        df_processed, scaler = scale_features(df_processed)
    
    return df_processed, encoders, scaler

def get_data_quality_report(df):
    """Generate data quality report"""
    report = {
        'total_rows': len(df),
        'total_columns': len(df.columns),
        'missing_values': df.isnull().sum().to_dict(),
        'missing_percentage': (df.isnull().sum() / len(df) * 100).to_dict(),
        'data_types': df.dtypes.to_dict(),
        'numeric_summary': df.describe().to_dict() if len(df.select_dtypes(include=[np.number]).columns) > 0 else {},
        'duplicate_rows': df.duplicated().sum()
    }
    return report
