"""
Reusable UI components for professional healthcare analytics interface
"""
import streamlit as st
import pandas as pd
from datetime import datetime
import plotly.graph_objects as go

def render_metric_card(label, value, change=None, change_type=None, help_text=None):
    """Render a professional metric card"""
    col1, col2 = st.columns([4, 1] if help_text else [1, 0])
    with col1:
        st.markdown(f"**{label}**")
        if help_text:
            with st.popover("ℹ️"):
                st.caption(help_text)
    st.metric(
        label="",  # Label already shown above
        value=value,
        delta=change if change else None
    )

def render_info_card(title, content, icon="ℹ️"):
    """Render an information card"""
    st.markdown(f"""
    <div class="info-card">
        <h3>{icon} {title}</h3>
        <div>{content}</div>
    </div>
    """, unsafe_allow_html=True)

def render_breadcrumb(items):
    """Render breadcrumb navigation"""
    breadcrumb_items = " › ".join(items)
    st.markdown(f'<div class="breadcrumb">{breadcrumb_items}</div>', unsafe_allow_html=True)

def render_empty_state(icon, title, message, action_button_text=None, action_button_key=None):
    """Render empty state with call-to-action"""
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown(f"""
        <div class="empty-state">
            <div class="empty-state-icon" style="font-size: 4rem;">{icon}</div>
            <h3>{title}</h3>
            <p style="color: var(--text-secondary);">{message}</p>
        </div>
        """, unsafe_allow_html=True)
        if action_button_text and action_button_key:
            st.button(action_button_text, key=action_button_key, type="primary", use_container_width=True)

def render_progress_indicator(current_step, total_steps, step_labels=None):
    """Render multi-step progress indicator"""
    progress = current_step / total_steps
    
    # Progress bar
    st.progress(progress)
    
    # Step labels
    if step_labels:
        cols = st.columns(total_steps)
        for i, (col, label) in enumerate(zip(cols, step_labels)):
            with col:
                if i < current_step:
                    status = "✅"
                    color = "var(--success-green)"
                elif i == current_step:
                    status = "🔄"
                    color = "var(--primary-blue)"
                else:
                    status = "⏸️"
                    color = "var(--text-secondary)"
                
                st.markdown(f"""
                <div style="text-align: center;">
                    <div style="color: {color}; font-size: 1.5rem;">{status}</div>
                    <div style="font-size: 0.75rem; color: {color}; margin-top: 0.25rem;">{label}</div>
                </div>
                """, unsafe_allow_html=True)

def render_data_preview(df, max_rows=10, show_stats=True):
    """Render professional data preview with statistics"""
    st.subheader("📊 Data Preview")
    
    # Statistics
    if show_stats:
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Total Rows", f"{len(df):,}")
        with col2:
            st.metric("Total Columns", len(df.columns))
        with col3:
            missing = df.isnull().sum().sum()
            st.metric("Missing Values", f"{missing:,}")
        with col4:
            duplicates = df.duplicated().sum()
            st.metric("Duplicate Rows", f"{duplicates:,}")
    
    # Data table
    st.dataframe(
        df.head(max_rows),
        use_container_width=True,
        height=400
    )
    
    if len(df) > max_rows:
        st.caption(f"Showing first {max_rows} of {len(df):,} rows")

def render_validation_results(errors, warnings, info_messages=None):
    """Render data validation results in a professional format"""
    if errors:
        for error in errors:
            st.error(f"❌ **Error:** {error}")
    
    if warnings:
        for warning in warnings:
            st.warning(f"⚠️ **Warning:** {warning}")
    
    if info_messages:
        for info in info_messages:
            st.info(f"ℹ️ **Info:** {info}")
    
    if not errors and not warnings and not info_messages:
        st.success("✅ Data validation passed successfully!")

def render_download_buttons(data, filename_prefix="data", formats=None):
    """Render download buttons for multiple formats"""
    if formats is None:
        formats = ["CSV", "Excel", "JSON"]
    
    cols = st.columns(len(formats))
    
    for col, format_type in zip(cols, formats):
        with col:
            if format_type == "CSV" and isinstance(data, pd.DataFrame):
                csv = data.to_csv(index=False)
                st.download_button(
                    label=f"📥 Download {format_type}",
                    data=csv,
                    file_name=f"{filename_prefix}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                    mime="text/csv",
                    use_container_width=True,
                    key=f"download_{format_type.lower()}"
                )
            elif format_type == "Excel" and isinstance(data, pd.DataFrame):
                # Note: This requires openpyxl
                try:
                    from io import BytesIO
                    output = BytesIO()
                    with pd.ExcelWriter(output, engine='openpyxl') as writer:
                        data.to_excel(writer, index=False)
                    excel_data = output.getvalue()
                    st.download_button(
                        label=f"📥 Download {format_type}",
                        data=excel_data,
                        file_name=f"{filename_prefix}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx",
                        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                        use_container_width=True,
                        key=f"download_{format_type.lower()}"
                    )
                except Exception as e:
                    st.error(f"Excel export not available: {str(e)}")
            elif format_type == "JSON" and isinstance(data, pd.DataFrame):
                json_data = data.to_json(orient='records', indent=2)
                st.download_button(
                    label=f"📥 Download {format_type}",
                    data=json_data,
                    file_name=f"{filename_prefix}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
                    mime="application/json",
                    use_container_width=True,
                    key=f"download_{format_type.lower()}"
                )

def render_status_badge(status, status_type="success"):
    """Render a status badge"""
    badge_class = {
        "success": "status-badge success",
        "warning": "status-badge warning",
        "info": "status-badge info"
    }.get(status_type, "status-badge")
    
    st.markdown(f'<span class="{badge_class}">{status}</span>', unsafe_allow_html=True)

def render_chart_container(chart, title=None, description=None):
    """Render a chart in a professional container"""
    st.markdown('<div class="chart-container">', unsafe_allow_html=True)
    
    if title:
        st.subheader(title)
    
    if description:
        st.caption(description)
    
    st.plotly_chart(chart, use_container_width=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

def render_help_tooltip(text, key=None):
    """Render a help tooltip"""
    if key:
        with st.popover("ℹ️", key=key):
            st.caption(text)
    else:
        with st.popover("ℹ️"):
            st.caption(text)

def render_section_header(title, description=None, icon=None):
    """Render a professional section header"""
    icon_text = f"{icon} " if icon else ""
    st.markdown(f"### {icon_text}{title}")
    if description:
        st.caption(description)
    st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)

def render_loading_state(message="Loading..."):
    """Render a professional loading state"""
    st.markdown(f"""
    <div class="loading-container">
        <div style="font-size: 2rem; margin-bottom: 1rem;">⏳</div>
        <div>{message}</div>
    </div>
    """, unsafe_allow_html=True)

def render_status_banner(has_data=False, data_count=None):
    """Render status banner (red when no data, green when data loaded)"""
    if has_data:
        banner_class = "status-banner data-loaded"
        icon = "✓"
        message = f"Data Loaded Successfully - {data_count:,} records analyzed" if data_count else "Data Loaded Successfully"
    else:
        banner_class = "status-banner no-data"
        icon = "📤"
        message = "Upload Data Now - No data currently loaded"
    
    st.markdown(f"""
    <div class="{banner_class}">
        <span>{icon}</span>
        <span>{message}</span>
    </div>
    """, unsafe_allow_html=True)

def render_module_card(icon, title, description):
    """Render a module card with icon and description"""
    st.markdown(f"""
    <div class="module-card">
        <div class="module-card-header">
            <span class="module-card-icon">{icon}</span>
            <h4 class="module-card-title">{title}</h4>
        </div>
        <p class="module-card-description">{description}</p>
    </div>
    """, unsafe_allow_html=True)

def render_step_card(icon, title, description, color="blue"):
    """Render a step card for getting started guide"""
    color_class = {
        "blue": "blue",
        "green": "green",
        "purple": "purple",
        "orange": "orange",
        "yellow": "yellow"
    }.get(color, "blue")
    
    icon_colors = {
        "blue": "#60A5FA",
        "green": "#34D399",
        "purple": "#A78BFA",
        "orange": "#FBBF24",
        "yellow": "#FCD34D"
    }
    
    st.markdown(f"""
    <div class="step-card {color_class}">
        <div class="step-card-content">
            <span class="step-icon" style="color: {icon_colors.get(color, "#60A5FA")};">{icon}</span>
            <div style="flex: 1;">
                <h3>{title}</h3>
                <p>{description}</p>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

def render_gradient_metric_card(label, value, color="blue"):
    """Render a gradient metric card"""
    st.markdown(f"""
    <div class="gradient-metric-card {color}">
        <div class="gradient-metric-label">{label}</div>
        <div class="gradient-metric-value">{value}</div>
    </div>
    """, unsafe_allow_html=True)

def render_success_message(message, details=None):
    """Render a success message"""
    st.success(f"✅ {message}")
    if details:
        with st.expander("View Details"):
            st.write(details)

def render_error_message(message, details=None):
    """Render a user-friendly error message (no tracebacks)"""
    st.error(f"❌ {message}")
    if details:
        with st.expander("View Details"):
            st.code(details, language="text")
