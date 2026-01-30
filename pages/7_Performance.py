"""
Page 7: Model Performance
"""
import streamlit as st
import pandas as pd
import numpy as np
from utils.visualization import (
    plot_actual_vs_predicted, plot_residuals, plot_model_comparison
)
from utils.authentication import login_page

st.set_page_config(page_title="Performance - Mortality Analytics", page_icon="📊", layout="wide")

# Check authentication
if 'authenticated' not in st.session_state or not st.session_state.authenticated:
    st.warning("⚠️ Please login to access this page.")
    if login_page():
        st.rerun()
    st.stop()

st.title("📊 Model Performance")
st.markdown("---")

# Check if models are trained
has_lr_model = 'linear_model' in st.session_state and st.session_state.linear_model is not None
has_ann_model = 'ann_model' in st.session_state and st.session_state.ann_model is not None

if not has_lr_model and not has_ann_model:
    st.warning("⚠️ No models trained yet. Please train models in the **Model Training** page first.")
    st.stop()

if 'df' not in st.session_state or st.session_state.df is None:
    st.warning("⚠️ No data loaded. Please upload data first.")
    st.stop()

df = st.session_state.df

# Performance Metrics Table
st.header("📋 Performance Metrics Table")

metrics_data = []

if has_lr_model and 'lr_results' in st.session_state:
    lr_metrics = st.session_state.lr_results['test_metrics']
    metrics_data.append({
        'Model': 'Linear Regression',
        'RMSE': lr_metrics['RMSE'],
        'MAE': lr_metrics['MAE'],
        'R²': lr_metrics['R²'],
        'MAPE': lr_metrics['MAPE']
    })

if has_ann_model and 'ann_results' in st.session_state:
    ann_metrics = st.session_state.ann_results['test_metrics']
    metrics_data.append({
        'Model': 'ANN',
        'RMSE': ann_metrics['RMSE'],
        'MAE': ann_metrics['MAE'],
        'R²': ann_metrics['R²'],
        'MAPE': ann_metrics['MAPE']
    })

if metrics_data:
    metrics_df = pd.DataFrame(metrics_data)
    metrics_df = metrics_df.round(6)
    st.dataframe(metrics_df, use_container_width=True)
    
    # Format MAPE as percentage
    display_df = metrics_df.copy()
    display_df['MAPE'] = display_df['MAPE'].apply(lambda x: f"{x:.2f}%")
    st.dataframe(display_df, use_container_width=True)

# Model Comparison Summary
if has_lr_model and has_ann_model:
    st.header("⚖️ Model Comparison Summary")
    
    if 'lr_results' in st.session_state and 'ann_results' in st.session_state:
        metrics_dict = {
            'Linear Regression': st.session_state.lr_results['test_metrics'],
            'ANN': st.session_state.ann_results['test_metrics']
        }
        
        fig_comparison = plot_model_comparison(metrics_dict)
        st.plotly_chart(fig_comparison, use_container_width=True)
        
        # Best model for each metric
        st.subheader("🏆 Best Model by Metric")
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            lr_rmse = metrics_dict['Linear Regression']['RMSE']
            ann_rmse = metrics_dict['ANN']['RMSE']
            best_rmse = "Linear Regression" if lr_rmse < ann_rmse else "ANN"
            st.metric("Best RMSE", best_rmse)
        
        with col2:
            lr_mae = metrics_dict['Linear Regression']['MAE']
            ann_mae = metrics_dict['ANN']['MAE']
            best_mae = "Linear Regression" if lr_mae < ann_mae else "ANN"
            st.metric("Best MAE", best_mae)
        
        with col3:
            lr_r2 = metrics_dict['Linear Regression']['R²']
            ann_r2 = metrics_dict['ANN']['R²']
            best_r2 = "Linear Regression" if lr_r2 > ann_r2 else "ANN"
            st.metric("Best R²", best_r2)
        
        with col4:
            lr_mape = metrics_dict['Linear Regression']['MAPE']
            ann_mape = metrics_dict['ANN']['MAPE']
            best_mape = "Linear Regression" if lr_mape < ann_mape else "ANN"
            st.metric("Best MAPE", best_mape)

# Actual vs Predicted Plots
st.header("📈 Actual vs Predicted Analysis")

if 'Mortality_Rate' in df.columns:
    col1, col2 = st.columns(2)
    
    with col1:
        if has_lr_model:
            st.subheader("Linear Regression")
            try:
                lr_predictions = st.session_state.linear_model.predict(df)
                actual = df['Mortality_Rate'].values
                
                fig_lr = plot_actual_vs_predicted(actual, lr_predictions, "Linear Regression")
                st.plotly_chart(fig_lr, use_container_width=True)
            except Exception as e:
                st.error(f"Error plotting LR: {str(e)}")
    
    with col2:
        if has_ann_model:
            st.subheader("ANN")
            try:
                ann_predictions = st.session_state.ann_model.predict(df)
                actual = df['Mortality_Rate'].values
                
                fig_ann = plot_actual_vs_predicted(actual, ann_predictions, "ANN")
                st.plotly_chart(fig_ann, use_container_width=True)
            except Exception as e:
                st.error(f"Error plotting ANN: {str(e)}")

# Residual Plots
st.header("🔍 Residual Analysis")

if 'Mortality_Rate' in df.columns:
    col1, col2 = st.columns(2)
    
    with col1:
        if has_lr_model:
            st.subheader("Linear Regression Residuals")
            try:
                lr_predictions = st.session_state.linear_model.predict(df)
                actual = df['Mortality_Rate'].values
                
                fig_lr_res = plot_residuals(actual, lr_predictions, "Linear Regression")
                st.plotly_chart(fig_lr_res, use_container_width=True)
            except Exception as e:
                st.error(f"Error plotting LR residuals: {str(e)}")
    
    with col2:
        if has_ann_model:
            st.subheader("ANN Residuals")
            try:
                ann_predictions = st.session_state.ann_model.predict(df)
                actual = df['Mortality_Rate'].values
                
                fig_ann_res = plot_residuals(actual, ann_predictions, "ANN")
                st.plotly_chart(fig_ann_res, use_container_width=True)
            except Exception as e:
                st.error(f"Error plotting ANN residuals: {str(e)}")

# Detailed Metrics Explanation
with st.expander("📚 Metrics Explanation"):
    st.markdown("""
    **RMSE (Root Mean Squared Error)**: Measures the average magnitude of errors. Lower is better.
    - Formula: √(Σ(actual - predicted)² / n)
    
    **MAE (Mean Absolute Error)**: Average of absolute differences. Lower is better.
    - Formula: Σ|actual - predicted| / n
    
    **R² (R-squared)**: Proportion of variance explained by the model. Higher is better (max 1.0).
    - Formula: 1 - (SS_res / SS_tot)
    
    **MAPE (Mean Absolute Percentage Error)**: Average percentage error. Lower is better.
    - Formula: (100/n) × Σ|(actual - predicted) / actual|
    
    **Residuals**: Differences between actual and predicted values. Should be randomly distributed around zero.
    """)

# Model Details
st.header("🔧 Model Details")

if has_lr_model:
    with st.expander("Linear Regression Details"):
        if 'lr_results' in st.session_state:
            results = st.session_state.lr_results
            st.markdown("**Coefficients:**")
            if 'coefficients' in results and 'feature_names' in results:
                coef_df = pd.DataFrame({
                    'Feature': results['feature_names'],
                    'Coefficient': results['coefficients']
                })
                st.dataframe(coef_df, use_container_width=True)
            
            st.markdown(f"**Intercept:** {results.get('intercept', 'N/A')}")
            
            st.markdown("**Model Equation:**")
            if 'feature_names' in results and 'coefficients' in results:
                equation = "Mortality_Rate = "
                equation += f"{results['intercept']:.6f}"
                for i, (feature, coef) in enumerate(zip(results['feature_names'], results['coefficients'])):
                    equation += f" + {coef:.6f} × {feature}"
                st.code(equation)

if has_ann_model:
    with st.expander("ANN Details"):
        if 'ann_results' in st.session_state:
            results = st.session_state.ann_results
            st.markdown("**Model Architecture:**")
            if 'model_summary' in results:
                st.text(results['model_summary'])
            
            st.markdown("**Training History:**")
            if 'history' in results:
                history = results['history']
                history_df = pd.DataFrame(history)
                st.dataframe(history_df.tail(10), use_container_width=True)
