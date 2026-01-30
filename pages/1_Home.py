"""
Page 1: Home/Overview - Professional Dashboard
"""
import streamlit as st
import pandas as pd
from utils.authentication import login_page
from utils.ui_components import (
    render_breadcrumb, render_metric_card, render_info_card, 
    render_empty_state, render_status_badge
)
from utils.styles import load_css
from utils.navigation import get_breadcrumb

st.set_page_config(page_title="Home - Mortality Analytics", page_icon="🏠", layout="wide")

# Load professional CSS
load_css()

# Check authentication
if 'authenticated' not in st.session_state or not st.session_state.authenticated:
    st.warning("⚠️ Please login to access this page.")
    if login_page():
        st.rerun()
    st.stop()

# Breadcrumb
render_breadcrumb(get_breadcrumb("Home"))

# Professional Header
st.markdown("""
<div class="main-header">
    <h1>🏥 Smart Analytics System for Mortality Prediction</h1>
    <p>Greater Accra, Ghana | Professional Healthcare Analytics Platform</p>
</div>
""", unsafe_allow_html=True)

# Quick Stats Dashboard
st.header("📊 Dashboard Overview")

if 'df' in st.session_state and st.session_state.df is not None:
    df = st.session_state.df
    
    # Calculate metrics
    total_records = len(df)
    
    if 'Year' in df.columns:
        years = df['Year'].unique()
        year_range = f"{int(min(years))} - {int(max(years))}"
    else:
        year_range = "N/A"
    
    if 'Mortality_Rate' in df.columns:
        avg_mortality = df['Mortality_Rate'].mean()
        avg_mortality_str = f"{avg_mortality:.4f}"
    else:
        avg_mortality_str = "N/A"
    
    if 'Deaths' in df.columns:
        total_deaths = int(df['Deaths'].sum())
        total_deaths_str = f"{total_deaths:,}"
    else:
        total_deaths_str = "N/A"
    
    # Metric Cards
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Records", f"{total_records:,}")
    
    with col2:
        st.metric("Year Range", year_range)
    
    with col3:
        st.metric("Avg Mortality Rate", avg_mortality_str)
    
    with col4:
        st.metric("Total Deaths", total_deaths_str)
    
    st.markdown("---")
    
    # Quick Actions
    st.subheader("🚀 Quick Actions")
    
    action_col1, action_col2, action_col3, action_col4 = st.columns(4)
    
    with action_col1:
        if st.button("📤 Upload New Data", use_container_width=True, type="primary"):
            st.switch_page("pages/2_Data_Upload.py")
    
    with action_col2:
        if st.button("📊 Explore Data", use_container_width=True):
            st.switch_page("pages/3_EDA.py")
    
    with action_col3:
        if st.button("🤖 Train Models", use_container_width=True):
            st.switch_page("pages/4_Model_Training.py")
    
    with action_col4:
        if st.button("🔮 Generate Forecasts", use_container_width=True):
            st.switch_page("pages/5_Forecasting.py")
    
    st.markdown("---")
    
    # Model Status Cards
    st.subheader("🤖 Model Status")
    
    model_col1, model_col2 = st.columns(2)
    
    with model_col1:
        render_info_card(
            "Linear Regression Model",
            "✅ Model is trained and ready for forecasting" if ('linear_model' in st.session_state and st.session_state.linear_model is not None) else "⏸️ Model not trained yet. Navigate to Model Training to begin.",
            icon="📉"
        )
    
    with model_col2:
        render_info_card(
            "Artificial Neural Network (ANN)",
            "✅ Model is trained and ready for forecasting" if ('ann_model' in st.session_state and st.session_state.ann_model is not None) else "⏸️ Model not trained yet. Navigate to Model Training to begin.",
            icon="🧠"
        )
    
else:
    # Empty State
    render_empty_state(
        icon="📊",
        title="No Data Loaded",
        message="Get started by uploading your mortality data. The system supports CSV and Excel formats with automatic validation.",
        action_button_text="📤 Upload Data Now",
        action_button_key="empty_state_upload"
    )
    
    if st.session_state.get('empty_state_upload'):
        st.switch_page("pages/2_Data_Upload.py")

# System Overview
st.markdown("---")
st.header("📋 System Overview")

col1, col2, col3 = st.columns(3)

with col1:
    render_info_card(
        "📊 Data Management",
        """
        <ul style="margin: 0; padding-left: 1.5rem;">
            <li>CSV/Excel file upload with drag-and-drop</li>
            <li>Automatic data validation and quality checks</li>
            <li>Missing value handling strategies</li>
            <li>Outlier detection and removal</li>
            <li>Feature scaling and encoding</li>
        </ul>
        """
    )

with col2:
    render_info_card(
        "🤖 Machine Learning",
        """
        <ul style="margin: 0; padding-left: 1.5rem;">
            <li>Linear Regression with interpretable coefficients</li>
            <li>Artificial Neural Networks (ANN)</li>
            <li>Hyperparameter configuration</li>
            <li>Model performance comparison</li>
            <li>Comprehensive evaluation metrics</li>
        </ul>
        """
    )

with col3:
    render_info_card(
        "📈 Analytics & Visualization",
        """
        <ul style="margin: 0; padding-left: 1.5rem;">
            <li>Mortality trend analysis over time</li>
            <li>Age-specific pattern identification</li>
            <li>Sex-based mortality comparisons</li>
            <li>Correlation and statistical analysis</li>
            <li>Interactive forecast visualizations</li>
        </ul>
        """
    )

# Workflow Guide
st.markdown("---")
st.header("🧭 Getting Started Guide")

workflow_steps = [
    {
        "step": "1",
        "title": "Upload Data",
        "description": "Navigate to Data Upload page and upload your mortality data in CSV or Excel format.",
        "icon": "📤"
    },
    {
        "step": "2",
        "title": "Explore Data",
        "description": "Use the EDA page to understand your data patterns, trends, and relationships.",
        "icon": "📊"
    },
    {
        "step": "3",
        "title": "Train Models",
        "description": "Train Linear Regression and/or ANN models with configurable hyperparameters.",
        "icon": "🤖"
    },
    {
        "step": "4",
        "title": "Generate Forecasts",
        "description": "Create mortality predictions for future years with confidence intervals.",
        "icon": "🔮"
    },
    {
        "step": "5",
        "title": "Analyze & Export",
        "description": "Visualize results, compare models, and export reports in multiple formats.",
        "icon": "📈"
    }
]

for i, step in enumerate(workflow_steps):
    if i > 0:
        st.markdown("")
    
    step_col1, step_col2 = st.columns([1, 4])
    with step_col1:
        st.markdown(f"""
        <div style="text-align: center; padding: 1rem;">
            <div style="font-size: 2rem; margin-bottom: 0.5rem;">{step['icon']}</div>
            <div style="font-size: 2rem; font-weight: bold; color: var(--primary-blue);">{step['step']}</div>
        </div>
        """, unsafe_allow_html=True)
    
    with step_col2:
        st.markdown(f"### {step['title']}")
        st.markdown(step['description'])

# Data Format Info
with st.expander("📝 Expected Data Format", expanded=False):
    st.markdown("""
    Your CSV/Excel file should contain the following columns:
    
    | Column | Description | Example |
    |--------|-------------|---------|
    | **Year** | Calendar year (numeric) | 2015, 2016, 2017 |
    | **Age_Group** | Age group category (string) | "0-4", "5-14", "15-24" |
    | **Sex** | Gender (string) | "Male", "Female" |
    | **Deaths** | Number of deaths (numeric) | 150, 130, 45 |
    | **Population** | Population size (numeric) | 50000, 48000, 75000 |
    | **Mortality_Rate** | Mortality rate (numeric, optional) | 0.003, 0.0027, 0.0006 |
    
    **Note:** If Mortality_Rate is not provided, it will be automatically calculated as Deaths/Population.
    """)
    
    example_data = {
        'Year': [2015, 2015, 2015, 2016, 2016, 2016],
        'Age_Group': ['0-4', '0-4', '5-14', '0-4', '0-4', '5-14'],
        'Sex': ['Male', 'Female', 'Male', 'Male', 'Female', 'Male'],
        'Deaths': [150, 130, 45, 160, 140, 50],
        'Population': [50000, 48000, 75000, 51000, 49000, 76000],
        'Mortality_Rate': [0.003, 0.0027, 0.0006, 0.0031, 0.0029, 0.00066]
    }
    example_df = pd.DataFrame(example_data)
    st.dataframe(example_df, use_container_width=True)

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: var(--text-secondary); padding: 2rem 0;">
    <p><strong>Mortality Analytics System</strong> | Greater Accra, Ghana</p>
    <p>For Health Officials, Researchers, and Insurance Professionals</p>
    <p style="font-size: 0.875rem;">© 2024 | Powered by Machine Learning & Data Analytics</p>
</div>
""", unsafe_allow_html=True)
