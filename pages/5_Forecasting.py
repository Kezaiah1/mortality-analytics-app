"""
Page 5: Mortality Forecasting
"""
import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime
from utils.authentication import login_page

st.set_page_config(page_title="Forecasting - Mortality Analytics", page_icon="🔮", layout="wide")

# Check authentication
if 'authenticated' not in st.session_state or not st.session_state.authenticated:
    st.warning("⚠️ Please login to access this page.")
    if login_page():
        st.rerun()
    st.stop()

st.title("🔮 Mortality Forecasting")
st.markdown("---")

# Check if models are trained
has_lr_model = 'linear_model' in st.session_state and st.session_state.linear_model is not None
has_ann_model = 'ann_model' in st.session_state and st.session_state.ann_model is not None

if not has_lr_model and not has_ann_model:
    st.warning("⚠️ No models trained yet. Please train models in the **Model Training** page first.")
    st.stop()

if 'df' in st.session_state and st.session_state.df is not None:
    df = st.session_state.df
    
    # Forecast Configuration
    st.header("⚙️ Forecast Configuration")
    
    col1, col2 = st.columns(2)
    
    with col1:
        forecast_horizon = st.number_input(
            "Forecast Horizon (years ahead)",
            1, 10, 5, 1,
            help="Number of years to forecast into the future"
        )
        
        # Get available years from data
        if 'Year' in df.columns:
            max_year = int(df['Year'].max())
            start_year = st.number_input(
                "Start Year for Forecast",
                int(df['Year'].min()), max_year + 10, max_year + 1, 1
            )
        else:
            start_year = datetime.now().year + 1
            st.info(f"Year column not found. Starting from {start_year}")
    
    with col2:
        # Model selection
        selected_models = []
        if has_lr_model:
            selected_models.append("Linear Regression")
        if has_ann_model:
            selected_models.append("ANN")
        
        models_to_use = st.multiselect(
            "Select models for forecasting",
            selected_models,
            default=selected_models
        )
    
    # Input Scenarios
    st.header("📋 Input Scenarios")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Age groups
        if 'Age_Group' in df.columns:
            age_groups = sorted(df['Age_Group'].unique().tolist())
            selected_ages = st.multiselect(
                "Select Age Groups",
                age_groups,
                default=age_groups[:min(3, len(age_groups))],
                help="Select age groups to forecast"
            )
        else:
            selected_ages = []
            st.warning("Age_Group column not found in data")
    
    with col2:
        # Sex
        if 'Sex' in df.columns:
            sex_options = df['Sex'].unique().tolist()
            selected_sex = st.multiselect(
                "Select Sex",
                sex_options,
                default=sex_options,
                help="Select sex categories to forecast"
            )
        else:
            selected_sex = []
            st.warning("Sex column not found in data")
    
    # Generate Forecast
    if st.button("🔮 Generate Forecast", type="primary", use_container_width=True):
        if not models_to_use:
            st.error("Please select at least one model for forecasting.")
            st.stop()
        
        if not selected_ages or not selected_sex:
            st.error("Please select at least one age group and sex category.")
            st.stop()
        
        with st.spinner("Generating forecasts..."):
            try:
                forecasts = {}
                
                # Create forecast scenarios
                forecast_data = []
                for year in range(start_year, start_year + forecast_horizon):
                    for age in selected_ages:
                        for sex in selected_sex:
                            forecast_data.append({
                                'Year': year,
                                'Age_Group': age,
                                'Sex': sex
                            })
                
                forecast_df = pd.DataFrame(forecast_data)
                
                # Generate predictions for each model
                if "Linear Regression" in models_to_use and has_lr_model:
                    with st.spinner("Linear Regression forecasting..."):
                        lr_predictions = st.session_state.linear_model.predict(forecast_df)
                        forecast_df['LR_Prediction'] = lr_predictions
                        forecasts['Linear Regression'] = forecast_df.copy()
                
                if "ANN" in models_to_use and has_ann_model:
                    with st.spinner("ANN forecasting..."):
                        ann_predictions = st.session_state.ann_model.predict(forecast_df)
                        forecast_df['ANN_Prediction'] = ann_predictions
                        forecasts['ANN'] = forecast_df.copy()
                
                st.session_state.forecasts = forecasts
                st.session_state.forecast_df = forecast_df
                
                st.success("✅ Forecasts generated successfully!")
                
            except Exception as e:
                st.error(f"Error generating forecasts: {str(e)}")
    
    # Display Forecast Results
    if 'forecasts' in st.session_state and st.session_state.forecasts:
        st.header("📊 Forecast Results")
        
        forecast_df = st.session_state.forecast_df
        
        # Results Table
        st.subheader("Forecast Table")
        display_cols = ['Year', 'Age_Group', 'Sex']
        if 'LR_Prediction' in forecast_df.columns:
            display_cols.append('LR_Prediction')
        if 'ANN_Prediction' in forecast_df.columns:
            display_cols.append('ANN_Prediction')
        
        st.dataframe(
            forecast_df[display_cols].round(6),
            use_container_width=True,
            height=400
        )
        
        # Summary Statistics
        st.subheader("Summary Statistics")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if 'LR_Prediction' in forecast_df.columns:
                st.metric("LR Avg Prediction", f"{forecast_df['LR_Prediction'].mean():.6f}")
        with col2:
            if 'ANN_Prediction' in forecast_df.columns:
                st.metric("ANN Avg Prediction", f"{forecast_df['ANN_Prediction'].mean():.6f}")
        with col3:
            if 'LR_Prediction' in forecast_df.columns and 'ANN_Prediction' in forecast_df.columns:
                diff = abs(forecast_df['LR_Prediction'].mean() - forecast_df['ANN_Prediction'].mean())
                st.metric("Avg Difference", f"{diff:.6f}")
        
        # Year-wise Summary
        st.subheader("Year-wise Forecast Summary")
        if 'LR_Prediction' in forecast_df.columns or 'ANN_Prediction' in forecast_df.columns:
            year_summary = forecast_df.groupby('Year').agg({
                'LR_Prediction': 'mean' if 'LR_Prediction' in forecast_df.columns else 'count',
                'ANN_Prediction': 'mean' if 'ANN_Prediction' in forecast_df.columns else 'count'
            }).round(6)
            st.dataframe(year_summary, use_container_width=True)
        
        # Download Forecast Results
        st.header("💾 Download Forecast Results")
        csv = forecast_df.to_csv(index=False)
        st.download_button(
            label="📥 Download Forecast Results (CSV)",
            data=csv,
            file_name=f"forecast_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
            mime="text/csv",
            use_container_width=True
        )
        
        # Confidence Intervals (Simple approximation)
        st.header("📈 Confidence Intervals")
        st.info("💡 Confidence intervals are approximated based on model performance. For more accurate intervals, use ensemble methods or bootstrap techniques.")
        
        if 'LR_Prediction' in forecast_df.columns and 'lr_results' in st.session_state:
            lr_rmse = st.session_state.lr_results['test_metrics']['RMSE']
            forecast_df['LR_Lower'] = forecast_df['LR_Prediction'] - 1.96 * lr_rmse
            forecast_df['LR_Upper'] = forecast_df['LR_Prediction'] + 1.96 * lr_rmse
        
        if 'ANN_Prediction' in forecast_df.columns and 'ann_results' in st.session_state:
            ann_rmse = st.session_state.ann_results['test_metrics']['RMSE']
            forecast_df['ANN_Lower'] = forecast_df['ANN_Prediction'] - 1.96 * ann_rmse
            forecast_df['ANN_Upper'] = forecast_df['ANN_Prediction'] + 1.96 * ann_rmse
        
        if 'LR_Lower' in forecast_df.columns or 'ANN_Lower' in forecast_df.columns:
            ci_cols = ['Year', 'Age_Group', 'Sex']
            if 'LR_Prediction' in forecast_df.columns:
                ci_cols.extend(['LR_Prediction', 'LR_Lower', 'LR_Upper'])
            if 'ANN_Prediction' in forecast_df.columns:
                ci_cols.extend(['ANN_Prediction', 'ANN_Lower', 'ANN_Upper'])
            
            st.dataframe(forecast_df[ci_cols].round(6), use_container_width=True)

else:
    st.warning("⚠️ No data loaded. Please upload data in the **Data Upload & Preprocessing** page first.")
