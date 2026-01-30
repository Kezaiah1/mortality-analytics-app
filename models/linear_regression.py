"""
Linear Regression Model for Mortality Prediction
Equation: Mortality_Rate = β₀ + β₁(Age) + β₂(Sex) + β₃(Calendar_Year) + ε
"""
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
import pickle
import os
from models.model_utils import calculate_all_metrics

class MortalityLinearRegression:
    def __init__(self):
        self.model = LinearRegression()
        self.label_encoders = {}
        self.feature_names = []
        self.is_trained = False
        
    def prepare_features(self, df):
        """Prepare features for training"""
        df_prep = df.copy()
        
        # Encode categorical variables
        if 'Sex' in df_prep.columns:
            if 'Sex' not in self.label_encoders:
                self.label_encoders['Sex'] = LabelEncoder()
                df_prep['Sex_encoded'] = self.label_encoders['Sex'].fit_transform(df_prep['Sex'].astype(str))
            else:
                df_prep['Sex_encoded'] = self.label_encoders['Sex'].transform(df_prep['Sex'].astype(str))
        
        if 'Age_Group' in df_prep.columns:
            if 'Age_Group' not in self.label_encoders:
                self.label_encoders['Age_Group'] = LabelEncoder()
                df_prep['Age_Group_encoded'] = self.label_encoders['Age_Group'].fit_transform(df_prep['Age_Group'].astype(str))
            else:
                df_prep['Age_Group_encoded'] = self.label_encoders['Age_Group'].transform(df_prep['Age_Group'].astype(str))
        
        # Select features
        feature_cols = []
        if 'Year' in df_prep.columns:
            feature_cols.append('Year')
        if 'Age_Group_encoded' in df_prep.columns:
            feature_cols.append('Age_Group_encoded')
        elif 'Age_Group' in df_prep.columns and pd.api.types.is_numeric_dtype(df_prep['Age_Group']):
            feature_cols.append('Age_Group')
        if 'Sex_encoded' in df_prep.columns:
            feature_cols.append('Sex_encoded')
        
        self.feature_names = feature_cols
        
        X = df_prep[feature_cols].values if feature_cols else df_prep[['Year']].values
        
        return X, df_prep
    
    def train(self, df, target_col='Mortality_Rate', test_size=0.2, random_state=42):
        """Train the linear regression model"""
        try:
            # Prepare features
            X, df_prep = self.prepare_features(df)
            y = df_prep[target_col].values
            
            # Split data
            X_train, X_test, y_train, y_test = train_test_split(
                X, y, test_size=test_size, random_state=random_state
            )
            
            # Train model
            self.model.fit(X_train, y_train)
            self.is_trained = True
            
            # Calculate metrics
            y_train_pred = self.model.predict(X_train)
            y_test_pred = self.model.predict(X_test)
            
            train_metrics = calculate_all_metrics(y_train, y_train_pred)
            test_metrics = calculate_all_metrics(y_test, y_test_pred)
            
            return {
                'train_metrics': train_metrics,
                'test_metrics': test_metrics,
                'coefficients': self.model.coef_.tolist(),
                'intercept': self.model.intercept_,
                'feature_names': self.feature_names
            }
        except Exception as e:
            raise Exception(f"Error training linear regression model: {str(e)}")
    
    def predict(self, df):
        """Make predictions"""
        if not self.is_trained:
            raise Exception("Model not trained yet. Please train the model first.")
        
        X, _ = self.prepare_features(df)
        predictions = self.model.predict(X)
        return predictions
    
    def get_feature_importance(self):
        """Get feature importance (coefficients)"""
        if not self.is_trained:
            return None
        
        importance = dict(zip(self.feature_names, self.model.coef_))
        return importance
    
    def save_model(self, filepath):
        """Save model to file"""
        model_data = {
            'model': self.model,
            'label_encoders': self.label_encoders,
            'feature_names': self.feature_names,
            'is_trained': self.is_trained
        }
        with open(filepath, 'wb') as f:
            pickle.dump(model_data, f)
    
    def load_model(self, filepath):
        """Load model from file"""
        with open(filepath, 'rb') as f:
            model_data = pickle.load(f)
        
        self.model = model_data['model']
        self.label_encoders = model_data['label_encoders']
        self.feature_names = model_data['feature_names']
        self.is_trained = model_data['is_trained']
