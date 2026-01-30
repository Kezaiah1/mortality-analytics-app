"""
Page 6: Visualization & Comparison
"""
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from utils.visualization import (
    plot_forecast_comparison, plot_model_comparison,
    plot_actual_vs_predicted, plot_mortality_trends
)
from utils.authentication import login_page

st.set_page_config(page_title="Visualization - Mortality Analytics", page_icon="📈", layout="wide")

# Check authentication
if 'authenticated' not in st.session_state or not st.session_state.authenticated:
    st.warning("⚠️ Please login to access this page.")
    if login_page():
        st.rerun()
    st.stop()

st.title("📈 Visualization & Comparison")
st.markdown("---")

# Check data and models
has_data = 'df' in st.session_state and st.session_state.df is not None
has_lr_model = 'linear_model' in st.session_state and st.session_state.linear_model is not None
has_ann_model = 'ann_model' in st.session_state and st.session_state.ann_model is not None
has_forecasts = 'forecasts' in st.session_state and st.session_state.forecasts

if not has_data:
    st.warning("⚠️ No data loaded. Please upload data first.")
    st.stop()

df = st.session_state.df

# Historical vs Predicted
st.header("📊 Historical vs Predicted Mortality")

if has_lr_model or has_ann_model:
    # Get predictions on historical data
    historical_predictions = {}
    
    if has_lr_model:
        try:
            lr_pred = st.session_state.linear_model.predict(df)
            historical_predictions['Linear Regression'] = lr_pred
        except:
            pass
    
    if has_ann_model:
        try:
            ann_pred = st.session_state.ann_model.predict(df)
            historical_predictions['ANN'] = ann_pred
        except:
            pass
    
    if historical_predictions:
        # Create comparison dataframe
        comparison_df = df[['Year', 'Mortality_Rate']].copy() if 'Year' in df.columns and 'Mortality_Rate' in df.columns else None
        
        if comparison_df is not None:
            for model_name, predictions in historical_predictions.items():
                comparison_df[f'{model_name}_Predicted'] = predictions
            
            # Plot
            fig = go.Figure()
            
            # Historical
            fig.add_trace(go.Scatter(
                x=comparison_df['Year'],
                y=comparison_df['Mortality_Rate'],
                mode='lines+markers',
                name='Historical',
                line=dict(color='blue', width=2),
                marker=dict(size=6)
            ))
            
            # Predictions
            for model_name in historical_predictions.keys():
                fig.add_trace(go.Scatter(
                    x=comparison_df['Year'],
                    y=comparison_df[f'{model_name}_Predicted'],
                    mode='lines+markers',
                    name=f'{model_name} Predicted',
                    line=dict(width=2, dash='dash'),
                    marker=dict(size=6)
                ))
            
            fig.update_layout(
                title='Historical vs Predicted Mortality Rates',
                xaxis_title='Year',
                yaxis_title='Mortality Rate',
                hovermode='x unified',
                template='plotly_white',
                height=500
            )
            st.plotly_chart(fig, use_container_width=True)
    
    # Forecast Visualization
    if has_forecasts:
        st.subheader("🔮 Forecast Visualization")
        
        forecast_df = st.session_state.forecast_df
        
        # Aggregate by year for visualization
        if 'Year' in forecast_df.columns:
            year_forecast = forecast_df.groupby('Year').agg({
                'LR_Prediction': 'mean' if 'LR_Prediction' in forecast_df.columns else 'count',
                'ANN_Prediction': 'mean' if 'ANN_Prediction' in forecast_df.columns else 'count'
            }).reset_index()
            
            # Combine with historical
            if 'Year' in df.columns and 'Mortality_Rate' in df.columns:
                historical_agg = df.groupby('Year')['Mortality_Rate'].mean().reset_index()
                
                fig_forecast = plot_forecast_comparison(
                    historical_agg,
                    forecast_lr=year_forecast[['Year', 'LR_Prediction']].rename(columns={'LR_Prediction': 'Mortality_Rate'}) if 'LR_Prediction' in year_forecast.columns else None,
                    forecast_ann=year_forecast[['Year', 'ANN_Prediction']].rename(columns={'ANN_Prediction': 'Mortality_Rate'}) if 'ANN_Prediction' in year_forecast.columns else None
                )
                st.plotly_chart(fig_forecast, use_container_width=True)

# Model Comparison Charts
st.header("⚖️ Model Comparison")

if has_lr_model and has_ann_model:
    # Compare predictions
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Linear Regression vs ANN Predictions")
        
        if 'Mortality_Rate' in df.columns:
            try:
                lr_pred = st.session_state.linear_model.predict(df)
                ann_pred = st.session_state.ann_model.predict(df)
                
                comparison_data = pd.DataFrame({
                    'Actual': df['Mortality_Rate'].values,
                    'LR_Predicted': lr_pred,
                    'ANN_Predicted': ann_pred
                })
                
                fig = go.Figure()
                fig.add_trace(go.Scatter(
                    x=comparison_data['LR_Predicted'],
                    y=comparison_data['ANN_Predicted'],
                    mode='markers',
                    name='Predictions',
                    marker=dict(size=6, opacity=0.6)
                ))
                
                # Perfect agreement line
                min_val = min(comparison_data['LR_Predicted'].min(), comparison_data['ANN_Predicted'].min())
                max_val = max(comparison_data['LR_Predicted'].max(), comparison_data['ANN_Predicted'].max())
                fig.add_trace(go.Scatter(
                    x=[min_val, max_val],
                    y=[min_val, max_val],
                    mode='lines',
                    name='Perfect Agreement',
                    line=dict(color='red', width=2, dash='dash')
                ))
                
                fig.update_layout(
                    title='LR vs ANN Predictions',
                    xaxis_title='Linear Regression Prediction',
                    yaxis_title='ANN Prediction',
                    template='plotly_white',
                    height=400
                )
                st.plotly_chart(fig, use_container_width=True)
            except Exception as e:
                st.error(f"Error creating comparison: {str(e)}")
    
    with col2:
        st.subheader("Performance Metrics Comparison")
        
        metrics_dict = {}
        if 'lr_results' in st.session_state:
            metrics_dict['Linear Regression'] = st.session_state.lr_results['test_metrics']
        if 'ann_results' in st.session_state:
            metrics_dict['ANN'] = st.session_state.ann_results['test_metrics']
        
        if metrics_dict:
            fig_metrics = plot_model_comparison(metrics_dict)
            st.plotly_chart(fig_metrics, use_container_width=True)

# Age-group Breakdown
st.header("👥 Age-Group Breakdown Visualizations")

if 'Age_Group' in df.columns and (has_lr_model or has_ann_model):
    age_groups = sorted(df['Age_Group'].unique().tolist())
    selected_age = st.selectbox("Select Age Group", age_groups, key='age_viz')
    
    age_data = df[df['Age_Group'] == selected_age].copy()
    
    if 'Mortality_Rate' in age_data.columns:
        # Historical
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=age_data['Year'] if 'Year' in age_data.columns else range(len(age_data)),
            y=age_data['Mortality_Rate'],
            mode='lines+markers',
            name='Historical',
            line=dict(color='blue', width=2)
        ))
        
        # Predictions
        if has_lr_model:
            try:
                lr_pred = st.session_state.linear_model.predict(age_data)
                fig.add_trace(go.Scatter(
                    x=age_data['Year'] if 'Year' in age_data.columns else range(len(age_data)),
                    y=lr_pred,
                    mode='lines+markers',
                    name='LR Predicted',
                    line=dict(color='green', width=2, dash='dash')
                ))
            except:
                pass
        
        if has_ann_model:
            try:
                ann_pred = st.session_state.ann_model.predict(age_data)
                fig.add_trace(go.Scatter(
                    x=age_data['Year'] if 'Year' in age_data.columns else range(len(age_data)),
                    y=ann_pred,
                    mode='lines+markers',
                    name='ANN Predicted',
                    line=dict(color='orange', width=2, dash='dot')
                ))
            except:
                pass
        
        fig.update_layout(
            title=f'Mortality Trends for Age Group: {selected_age}',
            xaxis_title='Year',
            yaxis_title='Mortality Rate',
            template='plotly_white',
            height=400
        )
        st.plotly_chart(fig, use_container_width=True)

# Sex-Stratified Forecasts
st.header("⚥ Sex-Stratified Forecasts")

if 'Sex' in df.columns and has_forecasts:
    forecast_df = st.session_state.forecast_df
    
    sex_options = forecast_df['Sex'].unique().tolist()
    selected_sex_viz = st.selectbox("Select Sex", sex_options, key='sex_viz')
    
    sex_forecast = forecast_df[forecast_df['Sex'] == selected_sex_viz].copy()
    
    if 'Year' in sex_forecast.columns:
        sex_agg = sex_forecast.groupby('Year').agg({
            'LR_Prediction': 'mean' if 'LR_Prediction' in sex_forecast.columns else 'count',
            'ANN_Prediction': 'mean' if 'ANN_Prediction' in sex_forecast.columns else 'count'
        }).reset_index()
        
        fig = go.Figure()
        
        if 'LR_Prediction' in sex_agg.columns:
            fig.add_trace(go.Scatter(
                x=sex_agg['Year'],
                y=sex_agg['LR_Prediction'],
                mode='lines+markers',
                name='LR Forecast',
                line=dict(color='green', width=2)
            ))
        
        if 'ANN_Prediction' in sex_agg.columns:
            fig.add_trace(go.Scatter(
                x=sex_agg['Year'],
                y=sex_agg['ANN_Prediction'],
                mode='lines+markers',
                name='ANN Forecast',
                line=dict(color='orange', width=2)
            ))
        
        fig.update_layout(
            title=f'Forecast for {selected_sex_viz}',
            xaxis_title='Year',
            yaxis_title='Predicted Mortality Rate',
            template='plotly_white',
            height=400
        )
        st.plotly_chart(fig, use_container_width=True)

# Scenario Comparison Tool
st.header("🔍 Scenario Comparison Tool")

if has_forecasts:
    forecast_df = st.session_state.forecast_df
    
    col1, col2 = st.columns(2)
    
    with col1:
        scenario1_age = st.selectbox("Scenario 1 - Age Group", forecast_df['Age_Group'].unique(), key='sc1_age')
        scenario1_sex = st.selectbox("Scenario 1 - Sex", forecast_df['Sex'].unique(), key='sc1_sex')
    
    with col2:
        scenario2_age = st.selectbox("Scenario 2 - Age Group", forecast_df['Age_Group'].unique(), key='sc2_age')
        scenario2_sex = st.selectbox("Scenario 2 - Sex", forecast_df['Sex'].unique(), key='sc2_sex')
    
    if st.button("Compare Scenarios"):
        sc1_data = forecast_df[
            (forecast_df['Age_Group'] == scenario1_age) & 
            (forecast_df['Sex'] == scenario1_sex)
        ]
        sc2_data = forecast_df[
            (forecast_df['Age_Group'] == scenario2_age) & 
            (forecast_df['Sex'] == scenario2_sex)
        ]
        
        fig = go.Figure()
        
        if 'LR_Prediction' in sc1_data.columns:
            fig.add_trace(go.Scatter(
                x=sc1_data['Year'],
                y=sc1_data['LR_Prediction'],
                mode='lines+markers',
                name=f'Scenario 1 ({scenario1_age}, {scenario1_sex})',
                line=dict(color='blue', width=2)
            ))
            fig.add_trace(go.Scatter(
                x=sc2_data['Year'],
                y=sc2_data['LR_Prediction'],
                mode='lines+markers',
                name=f'Scenario 2 ({scenario2_age}, {scenario2_sex})',
                line=dict(color='red', width=2)
            ))
        
        fig.update_layout(
            title='Scenario Comparison',
            xaxis_title='Year',
            yaxis_title='Predicted Mortality Rate',
            template='plotly_white',
            height=400
        )
        st.plotly_chart(fig, use_container_width=True)
