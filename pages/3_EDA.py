"""
Page 3: Exploratory Data Analysis - Professional Interface
"""
import streamlit as st
import pandas as pd
from utils.visualization import (
    plot_mortality_trends, plot_age_mortality_patterns,
    plot_sex_comparison, plot_correlation_heatmap
)
from utils.authentication import login_page
from utils.ui_components import (
    render_breadcrumb, render_chart_container, render_download_buttons,
    render_section_header, render_help_tooltip, render_empty_state
)
from utils.styles import load_css
from utils.navigation import get_breadcrumb
from utils.caching import cached_quality_report

st.set_page_config(page_title="EDA - Mortality Analytics", page_icon="📊", layout="wide")

# Load professional CSS
load_css()

# Check authentication
if 'authenticated' not in st.session_state or not st.session_state.authenticated:
    st.warning("⚠️ Please login to access this page.")
    if login_page():
        st.rerun()
    st.stop()

# Breadcrumb
render_breadcrumb(get_breadcrumb("EDA"))

# Professional Header
st.markdown("""
<div class="main-header">
    <h1>📊 Exploratory Data Analysis</h1>
    <p>Discover patterns, trends, and insights in your mortality data</p>
</div>
""", unsafe_allow_html=True)

if 'df' in st.session_state and st.session_state.df is not None:
    df = st.session_state.df.copy()
    
    # Calculate mortality rate if needed
    if 'Mortality_Rate' not in df.columns:
        if 'Deaths' in df.columns and 'Population' in df.columns:
            df['Mortality_Rate'] = df['Deaths'] / df['Population']
            st.session_state.df = df
    
    # Quick Stats Banner
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Records", f"{len(df):,}")
    with col2:
        st.metric("Time Period", f"{int(df['Year'].min()) if 'Year' in df.columns else 'N/A'}-{int(df['Year'].max()) if 'Year' in df.columns else 'N/A'}")
    with col3:
        if 'Mortality_Rate' in df.columns:
            st.metric("Avg Mortality Rate", f"{df['Mortality_Rate'].mean():.4f}")
    with col4:
        if 'Deaths' in df.columns:
            st.metric("Total Deaths", f"{int(df['Deaths'].sum()):,}")
    
    st.markdown("---")
    
    # Mortality Trends Over Time
    render_section_header(
        "📈 Mortality Trends Over Time",
        "Analyze how mortality rates have changed over the years",
        icon="📈"
    )
    
    if 'Year' in df.columns and 'Mortality_Rate' in df.columns:
        # Interactive controls
        col1, col2 = st.columns([3, 1])
        with col1:
            group_by = None
            if st.checkbox("Group by category", key='group_trends'):
                group_options = []
                if 'Age_Group' in df.columns:
                    group_options.append('Age_Group')
                if 'Sex' in df.columns:
                    group_options.append('Sex')
                if group_options:
                    group_by = st.selectbox("Group by", group_options, key='trend_group')
        
        with col2:
            render_help_tooltip(
                "Group by category to compare trends across different age groups or sex categories.",
                key="trend_help"
            )
        
        with st.spinner("Generating trend chart..."):
            fig_trends = plot_mortality_trends(df, group_by=group_by)
            render_chart_container(
                fig_trends,
                title=None,
                description="Mortality rate trends over time. Hover over data points for detailed information."
            )
            
            # Export chart data
            if st.checkbox("Export trend data", key='export_trends'):
                trend_data = df.groupby(['Year', group_by] if group_by else ['Year'])['Mortality_Rate'].mean().reset_index() if group_by else df[['Year', 'Mortality_Rate']]
                render_download_buttons(trend_data, "trend_data", ["CSV", "Excel"])
    else:
        st.warning("⚠️ Required columns (Year, Mortality_Rate) not found in data.")
    
    # Age-Specific Mortality Patterns
    render_section_header(
        "👥 Age-Specific Mortality Patterns",
        "Compare mortality rates across different age groups",
        icon="👥"
    )
    
    if 'Age_Group' in df.columns and 'Mortality_Rate' in df.columns:
        with st.spinner("Generating age pattern chart..."):
            fig_age = plot_age_mortality_patterns(df)
            render_chart_container(
                fig_age,
                title=None,
                description="Average mortality rates by age group. Higher bars indicate higher mortality rates."
            )
        
        # Age group statistics
        st.subheader("📊 Age Group Statistics")
        age_stats = df.groupby('Age_Group')['Mortality_Rate'].agg(['mean', 'std', 'min', 'max']).round(4)
        age_stats.columns = ['Mean', 'Std Dev', 'Minimum', 'Maximum']
        st.dataframe(age_stats, use_container_width=True)
        
        render_download_buttons(age_stats, "age_statistics", ["CSV", "Excel"])
    else:
        st.warning("⚠️ Required columns (Age_Group, Mortality_Rate) not found in data.")
    
    # Sex-Based Mortality Comparison
    render_section_header(
        "⚥ Sex-Based Mortality Comparison",
        "Compare mortality patterns between males and females",
        icon="⚥"
    )
    
    if 'Sex' in df.columns and 'Mortality_Rate' in df.columns:
        group_by_sex = None
        if st.checkbox("Group by category for sex comparison", key='group_sex'):
            if 'Age_Group' in df.columns:
                group_by_sex = st.selectbox("Group by", ['Age_Group', 'Year'], key='sex_group')
        
        with st.spinner("Generating sex comparison chart..."):
            fig_sex = plot_sex_comparison(df, group_by=group_by_sex)
            render_chart_container(
                fig_sex,
                title=None,
                description="Mortality rate comparison by sex. Use the dropdown to see comparisons across age groups or years."
            )
        
        # Sex statistics
        st.subheader("📊 Sex Statistics")
        sex_stats = df.groupby('Sex')['Mortality_Rate'].agg(['mean', 'std', 'min', 'max']).round(4)
        sex_stats.columns = ['Mean', 'Std Dev', 'Minimum', 'Maximum']
        st.dataframe(sex_stats, use_container_width=True)
        
        render_download_buttons(sex_stats, "sex_statistics", ["CSV", "Excel"])
    else:
        st.warning("⚠️ Required columns (Sex, Mortality_Rate) not found in data.")
    
    # Correlation Heatmap
    render_section_header(
        "🔥 Correlation Analysis",
        "Explore relationships between numerical variables",
        icon="🔥"
    )
    
    numeric_cols = df.select_dtypes(include=['number']).columns.tolist()
    if len(numeric_cols) > 1:
        selected_cols = st.multiselect(
            "Select columns for correlation analysis",
            numeric_cols,
            default=numeric_cols[:min(10, len(numeric_cols))],
            key='corr_cols',
            help="Select numerical columns to include in the correlation heatmap"
        )
        
        if len(selected_cols) > 1:
            with st.spinner("Generating correlation heatmap..."):
                fig_corr = plot_correlation_heatmap(df, numeric_cols=selected_cols)
                render_chart_container(
                    fig_corr,
                    title=None,
                    description="Correlation values range from -1 (perfect negative correlation) to +1 (perfect positive correlation). Darker colors indicate stronger relationships."
                )
                
                # Export correlation matrix
                if st.checkbox("Export correlation matrix", key='export_corr'):
                    corr_matrix = df[selected_cols].corr()
                    render_download_buttons(corr_matrix, "correlation_matrix", ["CSV", "Excel"])
        else:
            st.warning("Please select at least 2 columns for correlation analysis.")
    else:
        st.warning("⚠️ Not enough numeric columns for correlation analysis.")
    
    # Statistical Summaries
    render_section_header(
        "📋 Statistical Summaries",
        "Comprehensive statistical overview of your data",
        icon="📋"
    )
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Overall Statistics")
        if 'Mortality_Rate' in df.columns:
            summary_stats = df['Mortality_Rate'].describe()
            st.dataframe(summary_stats.to_frame().T, use_container_width=True)
    
    with col2:
        st.subheader("Data Overview")
        overview = {
            'Total Records': len(df),
            'Total Columns': len(df.columns),
            'Numeric Columns': len(df.select_dtypes(include=['number']).columns),
            'Categorical Columns': len(df.select_dtypes(include=['object']).columns)
        }
        overview_df = pd.DataFrame([overview])
        st.dataframe(overview_df.T, use_container_width=True)
    
    # Year-wise Summary
    if 'Year' in df.columns:
        st.subheader("📅 Year-wise Summary")
        year_summary = df.groupby('Year').agg({
            'Deaths': 'sum' if 'Deaths' in df.columns else 'count',
            'Population': 'sum' if 'Population' in df.columns else 'count',
            'Mortality_Rate': 'mean' if 'Mortality_Rate' in df.columns else 'count'
        }).round(4)
        st.dataframe(year_summary, use_container_width=True)
        
        render_download_buttons(year_summary, "year_summary", ["CSV", "Excel"])

else:
    # Empty State
    render_empty_state(
        icon="📊",
        title="No Data Available",
        message="Please upload data in the Data Upload page to begin exploratory analysis.",
        action_button_text="📤 Upload Data Now",
        action_button_key="eda_empty_upload"
    )
    
    if st.session_state.get('eda_empty_upload'):
        st.switch_page("pages/2_Data_Upload.py")
