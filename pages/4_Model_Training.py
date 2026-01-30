"""
Page 4: Model Training - Professional Interface with Educational Content
"""
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from models.linear_regression import MortalityLinearRegression
from models.ann_model import MortalityANN
from config.config import (
    DEFAULT_ANN_LAYERS, DEFAULT_ANN_NEURONS, DEFAULT_LEARNING_RATE,
    DEFAULT_EPOCHS, DEFAULT_BATCH_SIZE, DEFAULT_VALIDATION_SPLIT
)
from utils.authentication import login_page
from utils.ui_components import (
    render_breadcrumb, render_section_header, render_help_tooltip,
    render_progress_indicator, render_chart_container, render_info_card,
    render_empty_state, render_success_message, render_error_message
)
from utils.styles import load_css
from utils.navigation import get_breadcrumb

st.set_page_config(page_title="Model Training - Mortality Analytics", page_icon="🤖", layout="wide")

# Load professional CSS
load_css()

# Check authentication
if 'authenticated' not in st.session_state or not st.session_state.authenticated:
    st.warning("⚠️ Please login to access this page.")
    if login_page():
        st.rerun()
    st.stop()

# Breadcrumb
render_breadcrumb(get_breadcrumb("Model Training"))

# Professional Header
st.markdown("""
<div class="main-header">
    <h1>🤖 Model Training</h1>
    <p>Train machine learning models to predict mortality patterns</p>
</div>
""", unsafe_allow_html=True)

if 'df' in st.session_state and st.session_state.df is not None:
    df = st.session_state.df
    
    # Ensure mortality rate exists
    if 'Mortality_Rate' not in df.columns:
        if 'Deaths' in df.columns and 'Population' in df.columns:
            df['Mortality_Rate'] = df['Deaths'] / df['Population']
            st.session_state.df = df
    
    # Model Selection Section
    render_section_header(
        "🎯 Step 1: Model Selection",
        "Choose which machine learning models to train",
        icon="🎯"
    )
    
    render_info_card(
        "About the Models",
        """
        <strong>Linear Regression:</strong> A simple, interpretable model that finds relationships between features (age, sex, year) and mortality rates. Fast to train and easy to understand.<br><br>
        <strong>Artificial Neural Network (ANN):</strong> A deep learning model that can capture complex non-linear patterns. More powerful but requires more configuration and training time.
        """,
        icon="ℹ️"
    )
    
    model_choice = st.multiselect(
        "Select models to train",
        ["Linear Regression", "Artificial Neural Network (ANN)"],
        default=["Linear Regression"],
        help="You can train one or both models to compare their performance"
    )
    
    if not model_choice:
        st.warning("⚠️ Please select at least one model to train.")
        st.stop()
    
    st.markdown("---")
    
    # Linear Regression Training
    if "Linear Regression" in model_choice:
        render_section_header(
            "📉 Linear Regression Model",
            "A simple, interpretable model for mortality prediction",
            icon="📉"
        )
        
        with st.expander("📚 Learn About Linear Regression", expanded=False):
            st.markdown("""
            **What is Linear Regression?**
            
            Linear Regression is a statistical method that models the relationship between features (input variables) 
            and a target (mortality rate) using a linear equation:
            
            ```
            Mortality_Rate = β₀ + β₁(Age) + β₂(Sex) + β₃(Year) + ε
            ```
            
            **Advantages:**
            - ✅ Fast training and prediction
            - ✅ Easy to interpret (coefficients show feature importance)
            - ✅ Works well with small datasets
            - ✅ No hyperparameter tuning required
            
            **Best for:** Quick insights and baseline predictions
            """)
        
        col1, col2 = st.columns(2)
        with col1:
            lr_test_size = st.slider(
                "Test Size",
                0.1, 0.4, 0.2, 0.05,
                key='lr_test',
                help="Percentage of data to use for testing model performance (remainder used for training)"
            )
        with col2:
            lr_random_state = st.number_input(
                "Random State",
                0, 1000, 42,
                key='lr_random',
                help="Seed for random number generator (ensures reproducible results)"
            )
        
        train_col1, train_col2, train_col3 = st.columns([1, 2, 1])
        with train_col2:
            if st.button("🚀 Train Linear Regression", type="primary", use_container_width=True, key='train_lr'):
                progress_bar = st.progress(0)
                status_text = st.empty()
                
                try:
                    status_text.text("Initializing model...")
                    progress_bar.progress(10)
                    
                    lr_model = MortalityLinearRegression()
                    
                    status_text.text("Training model on data...")
                    progress_bar.progress(50)
                    
                    results = lr_model.train(
                        df,
                        target_col='Mortality_Rate',
                        test_size=lr_test_size,
                        random_state=lr_random_state
                    )
                    
                    progress_bar.progress(90)
                    status_text.text("Saving model...")
                    
                    st.session_state.linear_model = lr_model
                    st.session_state.lr_results = results
                    
                    progress_bar.progress(100)
                    status_text.text("Complete!")
                    
                    render_success_message("Linear Regression model trained successfully!")
                    
                    # Display metrics in cards
                    st.subheader("📊 Training Results")
                    
                    col1, col2 = st.columns(2)
                    with col1:
                        st.markdown("**Training Metrics:**")
                        train_metrics = results['train_metrics']
                        st.metric("RMSE", f"{train_metrics['RMSE']:.6f}", help="Root Mean Squared Error - lower is better")
                        st.metric("MAE", f"{train_metrics['MAE']:.6f}", help="Mean Absolute Error - lower is better")
                        st.metric("R²", f"{train_metrics['R²']:.4f}", help="R-squared - closer to 1.0 is better")
                        st.metric("MAPE", f"{train_metrics['MAPE']:.2f}%", help="Mean Absolute Percentage Error - lower is better")
                    
                    with col2:
                        st.markdown("**Test Metrics:**")
                        test_metrics = results['test_metrics']
                        st.metric("RMSE", f"{test_metrics['RMSE']:.6f}")
                        st.metric("MAE", f"{test_metrics['MAE']:.6f}")
                        st.metric("R²", f"{test_metrics['R²']:.4f}")
                        st.metric("MAPE", f"{test_metrics['MAPE']:.2f}%")
                    
                    # Feature importance
                    st.subheader("🔍 Feature Importance (Coefficients)")
                    importance = lr_model.get_feature_importance()
                    if importance:
                        importance_df = pd.DataFrame({
                            'Feature': list(importance.keys()),
                            'Coefficient': list(importance.values())
                        })
                        st.dataframe(importance_df, use_container_width=True)
                        
                        with st.expander("📖 Understanding Coefficients"):
                            st.markdown("""
                            **What do coefficients mean?**
                            - **Positive coefficient**: As this feature increases, mortality rate increases
                            - **Negative coefficient**: As this feature increases, mortality rate decreases
                            - **Larger absolute value**: This feature has a stronger impact on mortality rate
                            """)
                
                except Exception as e:
                    render_error_message("Error training Linear Regression model", details=str(e))
                finally:
                    progress_bar.empty()
                    status_text.empty()
        
        st.markdown("---")
    
    # ANN Training
    if "Artificial Neural Network (ANN)" in model_choice:
        render_section_header(
            "🧠 Artificial Neural Network (ANN) Model",
            "A deep learning model for complex pattern recognition",
            icon="🧠"
        )
        
        with st.expander("📚 Learn About Neural Networks", expanded=False):
            st.markdown("""
            **What is an Artificial Neural Network?**
            
            An ANN is a machine learning model inspired by biological neural networks. It consists of layers of connected nodes (neurons) 
            that process information and learn complex patterns.
            
            **Architecture:**
            - **Input Layer**: Receives features (Age, Sex, Year)
            - **Hidden Layers**: Process information through weighted connections
            - **Output Layer**: Produces mortality rate predictions
            
            **Advantages:**
            - ✅ Can learn non-linear relationships
            - ✅ Handles complex patterns in data
            - ✅ Often more accurate than linear models
            
            **Considerations:**
            - ⚠️ Requires more training time
            - ⚠️ Needs hyperparameter tuning
            - ⚠️ Less interpretable than linear regression
            """)
        
        st.subheader("⚙️ Hyperparameter Configuration")
        st.caption("Configure the neural network architecture and training parameters")
        
        col1, col2 = st.columns(2)
        with col1:
            ann_layers = st.number_input(
                "Number of Hidden Layers",
                1, 5, DEFAULT_ANN_LAYERS,
                key='ann_layers',
                help="More layers can learn more complex patterns but may overfit"
            )
            ann_neurons_str = st.text_input(
                "Neurons per Layer (comma-separated)",
                value=",".join(map(str, DEFAULT_ANN_NEURONS)),
                help="e.g., 64,32 for two layers with 64 and 32 neurons respectively",
                key='ann_neurons'
            )
            learning_rate = st.number_input(
                "Learning Rate",
                0.0001, 0.1, DEFAULT_LEARNING_RATE,
                0.0001, format="%.4f",
                key='lr',
                help="How fast the model learns (lower = slower but more stable)"
            )
        
        with col2:
            epochs = st.number_input(
                "Epochs",
                10, 500, DEFAULT_EPOCHS, 10,
                key='epochs',
                help="Number of times the model sees the entire dataset"
            )
            batch_size = st.number_input(
                "Batch Size",
                8, 128, DEFAULT_BATCH_SIZE, 8,
                key='batch',
                help="Number of samples processed before updating the model"
            )
            validation_split = st.slider(
                "Validation Split",
                0.1, 0.4, DEFAULT_VALIDATION_SPLIT, 0.05,
                key='val_split',
                help="Percentage of training data used for validation"
            )
            dropout_rate = st.slider(
                "Dropout Rate",
                0.0, 0.5, 0.2, 0.05,
                key='dropout',
                help="Percentage of neurons randomly disabled during training (prevents overfitting)"
            )
        
        # Parse neurons
        try:
            neurons_list = [int(x.strip()) for x in ann_neurons_str.split(',') if x.strip().isdigit()]
            if not neurons_list:
                neurons_list = DEFAULT_ANN_NEURONS
                st.warning("Invalid neurons format. Using default values.")
        except:
            neurons_list = DEFAULT_ANN_NEURONS
            st.warning("Invalid neurons format. Using default values.")
        
        train_ann_col1, train_ann_col2, train_ann_col3 = st.columns([1, 2, 1])
        with train_ann_col2:
            if st.button("🚀 Train ANN", type="primary", use_container_width=True, key='train_ann'):
                progress_bar = st.progress(0)
                status_text = st.empty()
                epoch_progress = st.empty()
                
                try:
                    status_text.text("Building neural network architecture...")
                    progress_bar.progress(10)
                    
                    ann_model = MortalityANN(
                        hidden_layers=ann_layers,
                        neurons_per_layer=neurons_list,
                        learning_rate=learning_rate,
                        dropout_rate=dropout_rate
                    )
                    
                    status_text.text(f"Training model for {epochs} epochs...")
                    progress_bar.progress(20)
                    
                    # Custom training progress
                    class ProgressCallback:
                        def __init__(self, total_epochs):
                            self.total_epochs = total_epochs
                        
                        def on_epoch_end(self, epoch):
                            progress = 20 + int((epoch / self.total_epochs) * 70)
                            progress_bar.progress(progress)
                            epoch_progress.text(f"Epoch {epoch + 1}/{self.total_epochs}")
                    
                    results = ann_model.train(
                        df,
                        target_col='Mortality_Rate',
                        test_size=0.2,
                        validation_split=validation_split,
                        epochs=epochs,
                        batch_size=batch_size,
                        random_state=42,
                        verbose=0
                    )
                    
                    progress_bar.progress(95)
                    status_text.text("Evaluating model performance...")
                    
                    st.session_state.ann_model = ann_model
                    st.session_state.ann_results = results
                    
                    progress_bar.progress(100)
                    status_text.text("Complete!")
                    epoch_progress.empty()
                    
                    render_success_message("ANN model trained successfully!")
                    
                    # Display metrics
                    st.subheader("📊 Training Results")
                    
                    col1, col2 = st.columns(2)
                    with col1:
                        st.markdown("**Training Metrics:**")
                        train_metrics = results['train_metrics']
                        st.metric("RMSE", f"{train_metrics['RMSE']:.6f}")
                        st.metric("MAE", f"{train_metrics['MAE']:.6f}")
                        st.metric("R²", f"{train_metrics['R²']:.4f}")
                        st.metric("MAPE", f"{train_metrics['MAPE']:.2f}%")
                    
                    with col2:
                        st.markdown("**Test Metrics:**")
                        test_metrics = results['test_metrics']
                        st.metric("RMSE", f"{test_metrics['RMSE']:.6f}")
                        st.metric("MAE", f"{test_metrics['MAE']:.6f}")
                        st.metric("R²", f"{test_metrics['R²']:.4f}")
                        st.metric("MAPE", f"{test_metrics['MAPE']:.2f}%")
                    
                    # Training history
                    if 'history' in results:
                        st.subheader("📈 Training History")
                        history = results['history']
                        
                        fig = go.Figure()
                        fig.add_trace(go.Scatter(
                            y=history['loss'],
                            mode='lines',
                            name='Training Loss',
                            line=dict(color='#1E3A8A', width=2)
                        ))
                        if 'val_loss' in history:
                            fig.add_trace(go.Scatter(
                                y=history['val_loss'],
                                mode='lines',
                                name='Validation Loss',
                                line=dict(color='#EF4444', width=2)
                            ))
                        fig.update_layout(
                            title='Model Loss Over Epochs',
                            xaxis_title='Epoch',
                            yaxis_title='Loss',
                            template='plotly_white',
                            height=400
                        )
                        render_chart_container(
                            fig,
                            description="Loss decreases as the model learns. Validation loss should track training loss closely."
                        )
                
                except Exception as e:
                    render_error_message("Error training ANN model", details=str(e))
                finally:
                    progress_bar.empty()
                    status_text.empty()
        
        st.markdown("---")
    
    # Model Status Summary
    render_section_header(
        "📋 Model Status Summary",
        "Overview of trained models",
        icon="📋"
    )
    
    col1, col2 = st.columns(2)
    with col1:
        if 'linear_model' in st.session_state and st.session_state.linear_model is not None:
            render_info_card(
                "Linear Regression",
                "✅ Model is trained and ready for forecasting",
                icon="✅"
            )
        else:
            render_info_card(
                "Linear Regression",
                "⏸️ Model not trained yet",
                icon="⏸️"
            )
    
    with col2:
        if 'ann_model' in st.session_state and st.session_state.ann_model is not None:
            render_info_card(
                "ANN",
                "✅ Model is trained and ready for forecasting",
                icon="✅"
            )
        else:
            render_info_card(
                "ANN",
                "⏸️ Model not trained yet",
                icon="⏸️"
            )

else:
    render_empty_state(
        icon="📊",
        title="No Data Available",
        message="Please upload and preprocess your data before training models.",
        action_button_text="📤 Upload Data Now",
        action_button_key="training_empty_upload"
    )
    
    if st.session_state.get('training_empty_upload'):
        st.switch_page("pages/2_Data_Upload.py")
