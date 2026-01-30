"""
Artificial Neural Network Model for Mortality Prediction
Architecture: Multi-layer feedforward network
Mathematical representation: y_t = α₀ + Σ(α_j * g(β₀_j + Σ(β_i_j * y_{t-i}))) + ε_t
"""
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Dropout
from tensorflow.keras.callbacks import EarlyStopping, ModelCheckpoint
import os
import pickle
from models.model_utils import calculate_all_metrics

class MortalityANN:
    def __init__(self, hidden_layers=2, neurons_per_layer=[64, 32], learning_rate=0.001, 
                 activation='relu', dropout_rate=0.2):
        self.hidden_layers = hidden_layers
        self.neurons_per_layer = neurons_per_layer
        self.learning_rate = learning_rate
        self.activation = activation
        self.dropout_rate = dropout_rate
        self.model = None
        self.scaler = StandardScaler()
        self.label_encoders = {}
        self.feature_names = []
        self.is_trained = False
        
    def prepare_features(self, df, fit_scaler=True):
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
        
        # Scale features
        if fit_scaler:
            X = self.scaler.fit_transform(X)
        else:
            X = self.scaler.transform(X)
        
        return X, df_prep
    
    def build_model(self, input_dim):
        """Build the neural network architecture"""
        model = Sequential()
        
        # Input layer
        model.add(Dense(self.neurons_per_layer[0], input_dim=input_dim, activation=self.activation))
        if self.dropout_rate > 0:
            model.add(Dropout(self.dropout_rate))
        
        # Hidden layers
        for i in range(1, min(self.hidden_layers, len(self.neurons_per_layer))):
            neurons = self.neurons_per_layer[i] if i < len(self.neurons_per_layer) else self.neurons_per_layer[-1]
            model.add(Dense(neurons, activation=self.activation))
            if self.dropout_rate > 0:
                model.add(Dropout(self.dropout_rate))
        
        # Output layer (linear activation for regression)
        model.add(Dense(1, activation='linear'))
        
        # Compile model
        optimizer = keras.optimizers.Adam(learning_rate=self.learning_rate)
        model.compile(optimizer=optimizer, loss='mse', metrics=['mae'])
        
        self.model = model
        return model
    
    def train(self, df, target_col='Mortality_Rate', test_size=0.2, validation_split=0.2,
              epochs=100, batch_size=32, random_state=42, verbose=0):
        """Train the ANN model"""
        try:
            # Prepare features
            X, df_prep = self.prepare_features(df, fit_scaler=True)
            y = df_prep[target_col].values
            
            # Split data
            X_train, X_test, y_train, y_test = train_test_split(
                X, y, test_size=test_size, random_state=random_state
            )
            
            # Build model
            input_dim = X_train.shape[1]
            self.build_model(input_dim)
            
            # Callbacks
            early_stopping = EarlyStopping(
                monitor='val_loss',
                patience=10,
                restore_best_weights=True,
                verbose=verbose
            )
            
            # Train model
            history = self.model.fit(
                X_train, y_train,
                validation_split=validation_split,
                epochs=epochs,
                batch_size=batch_size,
                callbacks=[early_stopping],
                verbose=verbose
            )
            
            self.is_trained = True
            
            # Calculate metrics
            y_train_pred = self.model.predict(X_train, verbose=0).flatten()
            y_test_pred = self.model.predict(X_test, verbose=0).flatten()
            
            train_metrics = calculate_all_metrics(y_train, y_train_pred)
            test_metrics = calculate_all_metrics(y_test, y_test_pred)
            
            return {
                'train_metrics': train_metrics,
                'test_metrics': test_metrics,
                'history': history.history,
                'model_summary': str(self.model.summary())
            }
        except Exception as e:
            raise Exception(f"Error training ANN model: {str(e)}")
    
    def predict(self, df):
        """Make predictions"""
        if not self.is_trained:
            raise Exception("Model not trained yet. Please train the model first.")
        
        X, _ = self.prepare_features(df, fit_scaler=False)
        predictions = self.model.predict(X, verbose=0).flatten()
        return predictions
    
    def save_model(self, filepath):
        """Save model to file"""
        # Save Keras model
        model_path = filepath.replace('.pkl', '_model.h5')
        self.model.save(model_path)
        
        # Save scaler and encoders
        model_data = {
            'scaler': self.scaler,
            'label_encoders': self.label_encoders,
            'feature_names': self.feature_names,
            'is_trained': self.is_trained,
            'hidden_layers': self.hidden_layers,
            'neurons_per_layer': self.neurons_per_layer,
            'learning_rate': self.learning_rate,
            'activation': self.activation,
            'dropout_rate': self.dropout_rate,
            'model_path': model_path
        }
        with open(filepath, 'wb') as f:
            pickle.dump(model_data, f)
    
    def load_model(self, filepath):
        """Load model from file"""
        with open(filepath, 'rb') as f:
            model_data = pickle.load(f)
        
        self.scaler = model_data['scaler']
        self.label_encoders = model_data['label_encoders']
        self.feature_names = model_data['feature_names']
        self.is_trained = model_data['is_trained']
        self.hidden_layers = model_data['hidden_layers']
        self.neurons_per_layer = model_data['neurons_per_layer']
        self.learning_rate = model_data['learning_rate']
        self.activation = model_data['activation']
        self.dropout_rate = model_data['dropout_rate']
        
        # Load Keras model
        self.model = keras.models.load_model(model_data['model_path'])
