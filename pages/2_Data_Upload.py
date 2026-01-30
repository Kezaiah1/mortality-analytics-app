"""
Page 2: Data Upload & Preprocessing - Professional Interface
"""
import streamlit as st
import pandas as pd
from utils.data_preprocessing import (
    load_data, validate_data, preprocess_data, 
    get_data_quality_report, handle_missing_values, detect_outliers
)
from utils.authentication import login_page
from utils.ui_components import (
    render_breadcrumb, render_data_preview, render_validation_results,
    render_download_buttons, render_progress_indicator, render_help_tooltip,
    render_section_header, render_loading_state, render_success_message,
    render_error_message, render_empty_state
)
from utils.styles import load_css
from utils.navigation import get_breadcrumb

st.set_page_config(page_title="Data Upload - Mortality Analytics", page_icon="📤", layout="wide")

# Load professional CSS
load_css()

# Check authentication
if 'authenticated' not in st.session_state or not st.session_state.authenticated:
    st.warning("⚠️ Please login to access this page.")
    if login_page():
        st.rerun()
    st.stop()

# Breadcrumb
render_breadcrumb(get_breadcrumb("Data Upload"))

# Professional Header
st.markdown("""
<div class="main-header">
    <h1>📤 Data Upload & Preprocessing</h1>
    <p>Upload and prepare your mortality data for analysis</p>
</div>
""", unsafe_allow_html=True)

# Multi-step workflow indicator
st.subheader("📋 Workflow Steps")
render_progress_indicator(
    current_step=1 if 'df' not in st.session_state or st.session_state.df is None else 2,
    total_steps=3,
    step_labels=["Upload Data", "Validate & Preview", "Preprocess & Export"]
)

st.markdown("---")

# File Upload Section
render_section_header("📁 Step 1: Upload Data", "Supported formats: CSV, Excel (.xlsx, .xls)")

uploaded_file = st.file_uploader(
    "Choose a CSV or Excel file",
    type=['csv', 'xlsx', 'xls'],
    help="Drag and drop your file here or click to browse",
    label_visibility="visible"
)

if uploaded_file is not None:
    # Load data with progress
    with st.spinner("Loading data file..."):
        df = load_data(uploaded_file)
    
    if df is not None:
        st.session_state.df = df
        st.session_state.uploaded_file_name = uploaded_file.name
        
        render_success_message(
            f"File '{uploaded_file.name}' loaded successfully!",
            details=f"File size: {uploaded_file.size:,} bytes | Rows: {len(df):,} | Columns: {len(df.columns)}"
        )
        
        st.markdown("---")
        
        # Data Preview Section
        render_section_header("👀 Step 2: Data Preview & Validation", "Review your data and check for issues")
        
        render_data_preview(df, max_rows=10, show_stats=True)
        
        # Data Validation
        st.subheader("✅ Data Validation")
        
        with st.spinner("Validating data quality..."):
            errors, warnings = validate_data(df)
        
        render_validation_results(errors, warnings)
        
        if not errors:
            # Data Quality Report
            st.subheader("📊 Data Quality Report")
            
            quality_report = get_data_quality_report(df)
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Total Rows", f"{quality_report['total_rows']:,}")
            with col2:
                st.metric("Total Columns", quality_report['total_columns'])
            with col3:
                st.metric("Duplicate Rows", quality_report['duplicate_rows'])
            
            # Missing Values Details
            if any(quality_report['missing_values'].values()):
                st.subheader("Missing Values Analysis")
                missing_data = pd.DataFrame({
                    'Column': list(quality_report['missing_values'].keys()),
                    'Missing Count': list(quality_report['missing_values'].values()),
                    'Missing %': [f"{p:.2f}%" for p in quality_report['missing_percentage'].values()]
                })
                st.dataframe(missing_data, use_container_width=True)
            
            st.markdown("---")
            
            # Preprocessing Section
            render_section_header("⚙️ Step 3: Data Preprocessing", "Configure preprocessing options before analysis")
            
            st.info("💡 **Tip:** Preprocessing improves model performance and ensures data quality. Review the options below and click 'Preprocess Data' when ready.")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("🔧 Preprocessing Options")
                
                handle_missing = st.checkbox(
                    "Handle Missing Values",
                    value=True,
                    help="Fill or remove missing values in your dataset"
                )
                
                if handle_missing:
                    missing_strategy = st.selectbox(
                        "Missing Value Strategy",
                        ['mean', 'median', 'mode', 'zero'],
                        help="Mean: Average value | Median: Middle value | Mode: Most frequent | Zero: Fill with 0",
                        index=0
                    )
                else:
                    missing_strategy = 'mean'
                
                encode_cat = st.checkbox(
                    "Encode Categorical Variables",
                    value=True,
                    help="Convert text categories to numerical values for machine learning"
                )
                
                scale_features_flag = st.checkbox(
                    "Scale Features",
                    value=True,
                    help="Normalize numerical features to improve model performance"
                )
            
            with col2:
                st.subheader("🔍 Data Cleaning")
                
                remove_outliers = st.checkbox(
                    "Remove Outliers",
                    value=False,
                    help="Remove extreme values that may skew analysis"
                )
                
                if remove_outliers and 'Mortality_Rate' in df.columns:
                    outlier_indices = detect_outliers(df, 'Mortality_Rate')
                    st.info(f"🔍 Found **{len(outlier_indices)}** outliers in Mortality_Rate column")
                    if len(outlier_indices) > 0:
                        st.caption(f"Outliers will be removed during preprocessing")
            
            # Preprocess Button
            st.markdown("")
            preprocess_col1, preprocess_col2, preprocess_col3 = st.columns([1, 2, 1])
            with preprocess_col2:
                if st.button("🔄 Preprocess Data", type="primary", use_container_width=True):
                    with st.spinner("Preprocessing data... This may take a moment."):
                        try:
                            df_processed, encoders, scaler = preprocess_data(
                                df,
                                handle_missing=handle_missing,
                                missing_strategy=missing_strategy,
                                encode_cat=encode_cat,
                                scale_features_flag=scale_features_flag,
                                remove_outliers=remove_outliers
                            )
                            
                            st.session_state.df_processed = df_processed
                            st.session_state.encoders = encoders
                            st.session_state.scaler = scaler
                            
                            render_success_message(
                                "Data preprocessed successfully!",
                                details=f"Original rows: {len(df):,} | Processed rows: {len(df_processed):,}"
                            )
                            
                            # Show processed data preview
                            st.subheader("✨ Preprocessed Data Preview")
                            render_data_preview(df_processed, max_rows=10, show_stats=False)
                            
                        except Exception as e:
                            render_error_message(
                                "Error during preprocessing",
                                details=str(e)
                            )
            
            # Download Section
            if 'df_processed' in st.session_state and st.session_state.df_processed is not None:
                st.markdown("---")
                st.subheader("💾 Download Preprocessed Data")
                st.caption("Export your preprocessed data in multiple formats for further analysis or backup.")
                
                render_download_buttons(
                    st.session_state.df_processed,
                    filename_prefix="preprocessed_data",
                    formats=["CSV", "Excel", "JSON"]
                )
        
    else:
        render_error_message("Failed to load data. Please check the file format and try again.")

else:
    # Empty State
    render_empty_state(
        icon="📁",
        title="Ready to Upload Data",
        message="Upload your mortality data to begin analysis. The system supports CSV and Excel formats with automatic validation and preprocessing.",
        action_button_text=None,
        action_button_key=None
    )
    
    # Upload Instructions
    with st.expander("📖 Upload Instructions", expanded=True):
        st.markdown("""
        ### How to Upload Data:
        
        1. **Prepare your file**: Ensure your data follows the expected format (see below)
        2. **Click or drag**: Use the upload area above to select your file
        3. **Wait for validation**: The system will automatically validate your data
        4. **Review results**: Check the validation report and data preview
        5. **Preprocess**: Configure preprocessing options and process your data
        
        ### Expected Data Format:
        
        Your CSV/Excel file should include these columns:
        - **Year**: Calendar year (e.g., 2015, 2016)
        - **Age_Group**: Age category (e.g., "0-4", "5-14", "15-24")
        - **Sex**: Gender ("Male" or "Female")
        - **Deaths**: Number of deaths (numeric)
        - **Population**: Population size (numeric)
        - **Mortality_Rate**: Mortality rate (optional, will be calculated if missing)
        
        ### Sample Data:
        """)
        
        example_data = {
            'Year': [2015, 2015, 2015, 2016, 2016],
            'Age_Group': ['0-4', '0-4', '5-14', '0-4', '0-4'],
            'Sex': ['Male', 'Female', 'Male', 'Male', 'Female'],
            'Deaths': [150, 130, 45, 160, 140],
            'Population': [50000, 48000, 75000, 51000, 49000],
            'Mortality_Rate': [0.003, 0.0027, 0.0006, 0.0031, 0.0029]
        }
        example_df = pd.DataFrame(example_data)
        st.dataframe(example_df, use_container_width=True)
