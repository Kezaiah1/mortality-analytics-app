"""
Enhanced navigation utilities for professional healthcare analytics interface
"""
import streamlit as st

# Page configuration
PAGES = {
    "Home": {
        "icon": "🏠",
        "path": "Home",
        "group": "Overview"
    },
    "Data Upload": {
        "icon": "📤",
        "path": "2_Data_Upload",
        "group": "Data Management"
    },
    "EDA": {
        "icon": "📊",
        "path": "3_EDA",
        "group": "Analysis"
    },
    "Model Training": {
        "icon": "🤖",
        "path": "4_Model_Training",
        "group": "Machine Learning"
    },
    "Forecasting": {
        "icon": "🔮",
        "path": "5_Forecasting",
        "group": "Machine Learning"
    },
    "Visualization": {
        "icon": "📈",
        "path": "6_Visualization",
        "group": "Analysis"
    },
    "Performance": {
        "icon": "📊",
        "path": "7_Performance",
        "group": "Machine Learning"
    }
}

PAGE_GROUPS = {
    "Overview": ["Home"],
    "Data Management": ["Data Upload"],
    "Analysis": ["EDA", "Visualization"],
    "Machine Learning": ["Model Training", "Forecasting", "Performance"]
}

# Explicit page order (by page name) - modify this list to rearrange sidebar
PAGE_ORDER = [
    "Home",
    "Data Upload",
    "EDA",
    "Visualization",
    "Model Training",
    "Forecasting",
    "Performance",
]


def set_page_order(new_order: list):
    """Set a new page order for the sidebar.

    new_order: list of page names present in PAGES. Any missing pages are appended.
    """
    global PAGE_ORDER
    # keep only valid names and preserve provided order
    valid = [p for p in new_order if p in PAGES]
    # append any pages that were omitted
    for p in PAGES:
        if p not in valid:
            valid.append(p)
    PAGE_ORDER = valid

def get_breadcrumb(page_name):
    """Generate breadcrumb items for a page"""
    if page_name == "Home":
        return ["Home"]
    
    page_info = PAGES.get(page_name, {})
    group = page_info.get("group", "Other")
    
    return ["Home", group, page_name]

def render_enhanced_sidebar():
    """Render enhanced sidebar with grouped sections"""
    st.sidebar.title("🏥 Mortality Analytics")
    st.sidebar.markdown("**Greater Accra, Ghana**")
    st.sidebar.markdown("---")
    
    # User info
    if 'username' in st.session_state and st.session_state.username:
        st.sidebar.markdown(f"**Logged in as:** {st.session_state.username}")
    
    # Quick Stats (if data loaded)
    if 'df' in st.session_state and st.session_state.df is not None:
        st.sidebar.markdown("### 📊 Quick Stats")
        df = st.session_state.df
        st.sidebar.metric("Records", f"{len(df):,}")
        if 'Year' in df.columns:
            years = df['Year'].unique()
            st.sidebar.metric("Year Range", f"{int(min(years))}-{int(max(years))}")
    
    st.sidebar.markdown("---")
    
    # Model Status
    st.sidebar.markdown("### 🤖 Model Status")
    lr_status = "✅ Trained" if ('linear_model' in st.session_state and st.session_state.linear_model is not None) else "⏸️ Not trained"
    ann_status = "✅ Trained" if ('ann_model' in st.session_state and st.session_state.ann_model is not None) else "⏸️ Not trained"
    
    st.sidebar.markdown(f"**Linear Regression:** {lr_status}")
    st.sidebar.markdown(f"**ANN:** {ann_status}")
    
    st.sidebar.markdown("---")
    
    # Navigation by groups
    
    
    # Help and Logout
    if 'authenticated' in st.session_state and st.session_state.authenticated:
        if st.sidebar.button("🚪 Logout", use_container_width=True):
            from utils.authentication import logout
            logout()
    
   
def get_current_page_name():
    """Get current page name from Streamlit page"""
    try:
        # Streamlit's page info is available via query params or session state
        # This is a workaround since Streamlit doesn't expose page name directly
        if hasattr(st, 'query_params'):
            page = st.query_params.get('page', 'Home')
        else:
            # Try to get from session state or default
            page = st.session_state.get('current_page', 'Home')
        return page
    except:
        return "Home"
