"""
Main Streamlit Application - Professional Mortality Analytics System
For Ghana Health Officials, Researchers, and Insurance Professionals
"""
import streamlit as st
import pandas as pd
from utils.authentication import login_page, logout
from utils.styles import load_css
from utils.navigation import render_enhanced_sidebar, get_breadcrumb
from utils.ui_components import (
    render_breadcrumb, render_info_card, render_empty_state,
    render_status_banner, render_module_card, render_step_card,
    render_gradient_metric_card
)

# Page configuration
st.set_page_config(
    page_title="Mortality Analytics System - Greater Accra, Ghana",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'Get Help': 'https://example.com/help',
        'Report a bug': 'https://example.com/bug',
        'About': "Mortality Analytics System for Greater Accra, Ghana"
    }
)

# Load professional CSS
load_css()

# Initialize session state
if 'authenticated' not in st.session_state:
    st.session_state.authenticated = False
if 'username' not in st.session_state:
    st.session_state.username = None
if 'df' not in st.session_state:
    st.session_state.df = None
if 'df_processed' not in st.session_state:
    st.session_state.df_processed = None

# Authentication
if not st.session_state.authenticated:
    login_page()
else:
    # Enhanced sidebar navigation
    render_enhanced_sidebar()
    
    # Main content area - Home Dashboard
    render_breadcrumb(get_breadcrumb("Home"))
    
    # Professional Header with gradient
    st.markdown("""
    <div style="background: linear-gradient(135deg, #6b21a8 0%, #4338ca 100%); 
                padding: 2rem; 
                border-radius: 0; 
                margin-bottom: 2rem;
                box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.3);">
        <h1 style="color: white; font-size: 2rem; font-weight: 700; margin: 0;">
            Mortality Analytics System
        </h1>
        <p style="color: #e9d5ff; margin: 0.5rem 0 0 0; font-size: 1rem;">
            Advanced mortality data analysis with AI and statistical modeling
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Status Banner
    has_data = 'df' in st.session_state and st.session_state.df is not None
    data_count = len(st.session_state.df) if has_data else None
    
    if not has_data:
        st.markdown("""
        <div style="background: linear-gradient(135deg, #dc2626 0%, #b91c1c 100%); 
                    padding: 1rem; 
                    text-align: center; 
                    margin-bottom: 2rem;
                    border-radius: 8px;
                    box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.3);">
            <p style="color: white; font-weight: 600; margin: 0; display: flex; align-items: center; justify-content: center; gap: 0.5rem;">
                <span style="font-size: 1.2rem;">📤</span>
                Upload Data Now - No data currently loaded
            </p>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, #16a34a 0%, #15803d 100%); 
                    padding: 1rem; 
                    text-align: center; 
                    margin-bottom: 2rem;
                    border-radius: 8px;
                    box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.3);">
            <p style="color: white; font-weight: 600; margin: 0;">
                ✓ Data Loaded Successfully - {data_count:,} records analyzed
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    if 'df' in st.session_state and st.session_state.df is not None:
        df = st.session_state.df
        
        # Dashboard Overview Header
        st.markdown("""
        <h2 style="color: white; font-size: 1.5rem; font-weight: 700; margin: 2rem 0 1.5rem 0;">
            Data Overview
        </h2>
        """, unsafe_allow_html=True)
        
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
            total_deaths_str = "Active"
        
        # Gradient Metric Cards
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown(f"""
            <div style="background: linear-gradient(135deg, #2563eb 0%, #1d4ed8 100%); 
                        padding: 1.5rem; 
                        border-radius: 12px;
                        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.3);">
                <h3 style="color: #93c5fd; font-size: 0.875rem; font-weight: 600; margin: 0 0 0.5rem 0;">
                    Total Records
                </h3>
                <p style="color: white; font-size: 2.5rem; font-weight: 700; margin: 0;">
                    {total_records:,}
                </p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div style="background: linear-gradient(135deg, #9333ea 0%, #7e22ce 100%); 
                        padding: 1.5rem; 
                        border-radius: 12px;
                        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.3);">
                <h3 style="color: #d8b4fe; font-size: 0.875rem; font-weight: 600; margin: 0 0 0.5rem 0;">
                    Date Range
                </h3>
                <p style="color: white; font-size: 2.5rem; font-weight: 700; margin: 0;">
                    {year_range}
                </p>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown(f"""
            <div style="background: linear-gradient(135deg, #16a34a 0%, #15803d 100%); 
                        padding: 1.5rem; 
                        border-radius: 12px;
                        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.3);">
                <h3 style="color: #86efac; font-size: 0.875rem; font-weight: 600; margin: 0 0 0.5rem 0;">
                    Status
                </h3>
                <p style="color: white; font-size: 1.5rem; font-weight: 700; margin: 0;">
                    Active
                </p>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("<div style='margin: 2rem 0;'></div>", unsafe_allow_html=True)
        
        # Quick Actions Section
        st.markdown("""
        <h3 style="color: white; font-size: 1.25rem; font-weight: 700; margin: 2rem 0 1rem 0;">
            🚀 Quick Actions
        </h3>
        """, unsafe_allow_html=True)
        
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
        
        st.markdown("<div style='margin: 2rem 0;'></div>", unsafe_allow_html=True)
        
        # Model Status Cards
        st.markdown("""
        <h3 style="color: white; font-size: 1.25rem; font-weight: 700; margin: 2rem 0 1rem 0;">
            🤖 Model Status
        </h3>
        """, unsafe_allow_html=True)
        
        model_col1, model_col2 = st.columns(2)
        
        linear_trained = 'linear_model' in st.session_state and st.session_state.linear_model is not None
        ann_trained = 'ann_model' in st.session_state and st.session_state.ann_model is not None
        
        with model_col1:
            status_icon = "✅" if linear_trained else "⏸️"
            status_text = "Model is trained and ready for forecasting" if linear_trained else "Model not trained yet. Navigate to Model Training to begin."
            st.markdown(f"""
            <div style="background: #1f2937; 
                        padding: 1.5rem; 
                        border-radius: 12px;
                        border: 1px solid #374151;
                        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.3);">
                <div style="display: flex; align-items: center; gap: 0.75rem; margin-bottom: 0.5rem;">
                    <span style="font-size: 1.25rem;">📉</span>
                    <h4 style="color: white; font-weight: 600; margin: 0;">Linear Regression Model</h4>
                </div>
                <p style="color: #9ca3af; font-size: 0.875rem; margin: 0;">
                    {status_icon} {status_text}
                </p>
            </div>
            """, unsafe_allow_html=True)
        
        with model_col2:
            status_icon = "✅" if ann_trained else "⏸️"
            status_text = "Model is trained and ready for forecasting" if ann_trained else "Model not trained yet. Navigate to Model Training to begin."
            st.markdown(f"""
            <div style="background: #1f2937; 
                        padding: 1.5rem; 
                        border-radius: 12px;
                        border: 1px solid #374151;
                        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.3);">
                <div style="display: flex; align-items: center; gap: 0.75rem; margin-bottom: 0.5rem;">
                    <span style="font-size: 1.25rem;">🧠</span>
                    <h4 style="color: white; font-weight: 600; margin: 0;">Artificial Neural Network (ANN)</h4>
                </div>
                <p style="color: #9ca3af; font-size: 0.875rem; margin: 0;">
                    {status_icon} {status_text}
                </p>
            </div>
            """, unsafe_allow_html=True)
        
    else:
        # Empty State
        st.markdown("""
        <div style="max-width: 56rem; margin: 0 auto;">
            <div style="background: #1f2937; 
                        padding: 3rem; 
                        text-align: center; 
                        border-radius: 12px;
                        border: 1px solid #374151;
                        margin-bottom: 2rem;
                        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.3);">
                <div style="font-size: 4rem; color: #4b5563; margin-bottom: 1rem;">💾</div>
                <h2 style="color: white; font-size: 1.5rem; font-weight: 700; margin-bottom: 0.5rem;">
                    No Data Loaded
                </h2>
                <p style="color: #9ca3af; margin-bottom: 1.5rem;">
                    Get started by uploading your mortality data. The system supports CSV and Excel formats with automatic validation.
                </p>
            </div>
        """, unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns([1, 1, 1])
        with col2:
            if st.button("📤 Upload Data Now", use_container_width=True, type="primary"):
                st.switch_page("pages/2_Data_Upload.py")
        
        st.markdown("</div>", unsafe_allow_html=True)
        
        # Getting Started Guide
        st.markdown("""
        <div style="max-width: 56rem; margin: 2rem auto 0 auto;">
            <div style="background: #1f2937; 
                        padding: 1.5rem; 
                        border-radius: 12px;
                        border: 1px solid #374151;
                        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.3);">
                <h2 style="color: white; font-size: 1.25rem; font-weight: 700; margin-bottom: 1.5rem; display: flex; align-items: center; gap: 0.5rem;">
                    <span style="color: #fb923c;">📖</span>
                    Getting Started Guide
                </h2>
        """, unsafe_allow_html=True)
        
        # Step 1: Upload Data
        st.markdown("""
        <div style="background: #374151; 
                    padding: 1.25rem; 
                    border-radius: 8px; 
                    border-left: 4px solid #3b82f6;
                    margin-bottom: 1rem;">
            <div style="display: flex; align-items: start; gap: 1rem;">
                <span style="color: #60a5fa; font-size: 1.5rem; margin-top: 0.25rem;">📤</span>
                <div style="flex: 1;">
                    <h3 style="color: white; font-size: 1.125rem; font-weight: 700; margin: 0 0 0.5rem 0;">
                        Upload Data
                    </h3>
                    <p style="color: #d1d5db; font-size: 0.875rem; margin: 0 0 0.75rem 0;">
                        Navigate to Data Upload page and upload your mortality data in CSV or Excel format.
                    </p>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns([2, 1, 2])
        with col2:
            if st.button("📤 Choose File", key="upload_guide", use_container_width=True, type="primary"):
                st.switch_page("pages/2_Data_Upload.py")
        
        # Step 2: Explore Data
        st.markdown("""
        <div style="background: #374151; 
                    padding: 1.25rem; 
                    border-radius: 8px; 
                    border-left: 4px solid #22c55e;
                    margin-bottom: 1rem;">
            <div style="display: flex; align-items: start; gap: 1rem;">
                <span style="color: #4ade80; font-size: 1.5rem; margin-top: 0.25rem;">📊</span>
                <div style="flex: 1;">
                    <h3 style="color: white; font-size: 1.125rem; font-weight: 700; margin: 0 0 0.5rem 0;">
                        Explore Data
                    </h3>
                    <p style="color: #d1d5db; font-size: 0.875rem; margin: 0;">
                        Use the EDA page to understand your data patterns, trends, and relationships.
                    </p>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Step 3: Train Models
        st.markdown("""
        <div style="background: #374151; 
                    padding: 1.25rem; 
                    border-radius: 8px; 
                    border-left: 4px solid #a855f7;
                    margin-bottom: 1rem;">
            <div style="display: flex; align-items: start; gap: 1rem;">
                <span style="color: #c084fc; font-size: 1.5rem; margin-top: 0.25rem;">🤖</span>
                <div style="flex: 1;">
                    <h3 style="color: white; font-size: 1.125rem; font-weight: 700; margin: 0 0 0.5rem 0;">
                        Train Models
                    </h3>
                    <p style="color: #d1d5db; font-size: 0.875rem; margin: 0;">
                        Train Linear Regression and/or ANN models with configurable hyperparameters.
                    </p>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Step 4: Generate Forecasts
        st.markdown("""
        <div style="background: #374151; 
                    padding: 1.25rem; 
                    border-radius: 8px; 
                    border-left: 4px solid #f97316;
                    margin-bottom: 1rem;">
            <div style="display: flex; align-items: start; gap: 1rem;">
                <span style="color: #fb923c; font-size: 1.5rem; margin-top: 0.25rem;">🔮</span>
                <div style="flex: 1;">
                    <h3 style="color: white; font-size: 1.125rem; font-weight: 700; margin: 0 0 0.5rem 0;">
                        Generate Forecasts
                    </h3>
                    <p style="color: #d1d5db; font-size: 0.875rem; margin: 0;">
                        Create mortality predictions for future years with confidence intervals.
                    </p>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Step 5: Analyze & Export
        st.markdown("""
        <div style="background: #374151; 
                    padding: 1.25rem; 
                    border-radius: 8px; 
                    border-left: 4px solid #eab308;
                    margin-bottom: 1rem;">
            <div style="display: flex; align-items: start; gap: 1rem;">
                <span style="color: #facc15; font-size: 1.5rem; margin-top: 0.25rem;">📈</span>
                <div style="flex: 1;">
                    <h3 style="color: white; font-size: 1.125rem; font-weight: 700; margin: 0 0 0.5rem 0;">
                        Analyze & Export
                    </h3>
                    <p style="color: #d1d5db; font-size: 0.875rem; margin: 0;">
                        Visualize results, compare models, and export reports in multiple formats.
                    </p>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Data Format Box
        st.markdown("""
        <div style="margin-top: 1.5rem; 
                    padding: 1rem; 
                    background: #111827; 
                    border-radius: 8px; 
                    border: 1px solid #374151;">
            <h4 style="color: white; font-weight: 600; margin: 0 0 0.5rem 0; display: flex; align-items: center; gap: 0.5rem;">
                <span style="color: #a855f7; font-size: 1rem;">▶</span>
                Expected Data Format
            </h4>
            <p style="color: #9ca3af; font-size: 0.875rem; margin: 0 0 0.5rem 0;">
                Your CSV/Excel should include columns like:
            </p>
            <code style="display: block; 
                        font-size: 0.75rem; 
                        background: #1f2937; 
                        padding: 0.5rem; 
                        border-radius: 4px; 
                        color: #86efac;">
                Year, Age_Group, Sex, Deaths, Population, Mortality_Rate
            </code>
        </div>
        </div>
        </div>
        """, unsafe_allow_html=True)
    
    # Footer
    st.markdown("""
    <div style="background: #111827; 
                border-top: 1px solid #374151; 
                padding: 1.5rem; 
                text-align: center; 
                color: #9ca3af; 
                font-size: 0.875rem;
                margin-top: 3rem;">
        <p style="margin: 0 0 0.25rem 0;">
            <strong>Mortality Analytics System</strong> | Greater Accra, Ghana
        </p>
        <p style="margin: 0.25rem 0;">
            For Health Officials, Researchers, and Insurance Professionals
        </p>
        <p style="margin: 0.5rem 0 0 0; font-size: 0.75rem;">
            © 2024 | Powered by Machine Learning & Data Analytics
        </p>
    </div>
    """, unsafe_allow_html=True)

    