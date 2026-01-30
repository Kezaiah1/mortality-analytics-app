"""
Enhanced CSS Styling for Dark Theme Mortality Analytics System
"""
import streamlit as st

def load_css():
    """Load enhanced dark theme CSS styling"""
    st.markdown("""
    <style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    
    /* Root Variables - Dark Theme */
    :root {
        --bg-primary: #111827;
        --bg-secondary: #1f2937;
        --bg-tertiary: #374151;
        --text-primary: #ffffff;
        --text-secondary: #9ca3af;
        --text-tertiary: #6b7280;
        --border-color: #374151;
        --accent-purple: #9333ea;
        --accent-blue: #3b82f6;
        --accent-green: #22c55e;
        --accent-red: #dc2626;
    }
    
    /* Global Styles */
    .stApp {
        background: linear-gradient(to bottom right, #111827, #1f2937, #111827);
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    
    /* Main Content Area */
    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
        max-width: 100%;
    }
    
    /* Headers */
    h1, h2, h3, h4, h5, h6 {
        color: var(--text-primary) !important;
        font-family: 'Inter', sans-serif !important;
        font-weight: 700 !important;
    }
    
    /* Paragraphs and Text */
    p, span, div {
        color: var(--text-secondary);
        font-family: 'Inter', sans-serif;
    }
    
    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background: var(--bg-secondary);
        border-right: 1px solid var(--border-color);
    }
    
    [data-testid="stSidebar"] .block-container {
        padding-top: 2rem;
    }
    
    /* Sidebar Text */
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {
        color: var(--text-primary) !important;
    }
    
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] label {
        color: var(--text-secondary) !important;
    }
    
    /* Sidebar Navigation Buttons */
    [data-testid="stSidebar"] .stButton button {
        width: 100%;
        background: var(--bg-tertiary);
        color: var(--text-secondary);
        border: none;
        border-radius: 8px;
        padding: 0.75rem 1rem;
        font-weight: 500;
        transition: all 0.2s ease;
        text-align: left;
    }
    
    [data-testid="stSidebar"] .stButton button:hover {
        background: var(--bg-primary);
        color: var(--text-primary);
        transform: translateX(2px);
    }
    
    /* Primary Buttons */
    .stButton button[kind="primary"] {
        background: linear-gradient(135deg, var(--accent-purple), #7e22ce);
        color: white;
        border: none;
        font-weight: 600;
        padding: 0.625rem 1.5rem;
        border-radius: 8px;
        transition: all 0.2s ease;
        box-shadow: 0 4px 6px -1px rgba(147, 51, 234, 0.3);
    }
    
    .stButton button[kind="primary"]:hover {
        background: linear-gradient(135deg, #7e22ce, var(--accent-purple));
        box-shadow: 0 10px 15px -3px rgba(147, 51, 234, 0.4);
        transform: translateY(-1px);
    }
    
    /* Secondary Buttons */
    .stButton button[kind="secondary"] {
        background: var(--bg-secondary);
        color: var(--text-primary);
        border: 1px solid var(--border-color);
        font-weight: 500;
        padding: 0.625rem 1.5rem;
        border-radius: 8px;
        transition: all 0.2s ease;
    }
    
    .stButton button[kind="secondary"]:hover {
        background: var(--bg-tertiary);
        border-color: var(--text-tertiary);
        transform: translateY(-1px);
    }
    
    /* Input Fields */
    .stTextInput input,
    .stNumberInput input,
    .stSelectbox select,
    .stMultiSelect select {
        background: var(--bg-secondary);
        color: var(--text-primary);
        border: 1px solid var(--border-color);
        border-radius: 8px;
        padding: 0.625rem;
        font-family: 'Inter', sans-serif;
    }
    
    .stTextInput input:focus,
    .stNumberInput input:focus,
    .stSelectbox select:focus {
        border-color: var(--accent-purple);
        box-shadow: 0 0 0 1px var(--accent-purple);
    }
    
    /* Metric Cards */
    [data-testid="stMetricValue"] {
        color: var(--text-primary);
        font-size: 2rem;
        font-weight: 700;
    }
    
    [data-testid="stMetricLabel"] {
        color: var(--text-secondary);
        font-size: 0.875rem;
        font-weight: 600;
    }
    
    /* DataFrames / Tables */
    .stDataFrame {
        background: var(--bg-secondary);
        border-radius: 8px;
        overflow: hidden;
    }
    
    .stDataFrame table {
        color: var(--text-primary);
    }
    
    .stDataFrame thead tr th {
        background: var(--bg-tertiary) !important;
        color: var(--text-primary) !important;
        font-weight: 600;
    }
    
    .stDataFrame tbody tr {
        background: var(--bg-secondary);
    }
    
    .stDataFrame tbody tr:hover {
        background: var(--bg-tertiary);
    }
    
    /* Charts */
    .js-plotly-plot {
        background: var(--bg-secondary) !important;
        border-radius: 12px;
        padding: 1rem;
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: transparent;
    }
    
    .stTabs [data-baseweb="tab"] {
        background: var(--bg-secondary);
        color: var(--text-secondary);
        border-radius: 8px 8px 0 0;
        padding: 0.75rem 1.5rem;
        font-weight: 500;
        border: 1px solid var(--border-color);
        border-bottom: none;
    }
    
    .stTabs [data-baseweb="tab"]:hover {
        background: var(--bg-tertiary);
        color: var(--text-primary);
    }
    
    .stTabs [aria-selected="true"] {
        background: var(--bg-tertiary) !important;
        color: var(--text-primary) !important;
        border-bottom: 2px solid var(--accent-purple);
    }
    
    /* Expanders */
    .streamlit-expanderHeader {
        background: var(--bg-secondary);
        color: var(--text-primary);
        border: 1px solid var(--border-color);
        border-radius: 8px;
        font-weight: 600;
    }
    
    .streamlit-expanderHeader:hover {
        background: var(--bg-tertiary);
    }
    
    .streamlit-expanderContent {
        background: var(--bg-secondary);
        border: 1px solid var(--border-color);
        border-top: none;
        border-radius: 0 0 8px 8px;
    }
    
    /* File Uploader */
    [data-testid="stFileUploader"] {
        background: var(--bg-secondary);
        border: 2px dashed var(--border-color);
        border-radius: 12px;
        padding: 2rem;
    }
    
    [data-testid="stFileUploader"]:hover {
        border-color: var(--accent-purple);
        background: var(--bg-tertiary);
    }
    
    /* Progress Bar */
    .stProgress > div > div {
        background: linear-gradient(90deg, var(--accent-purple), var(--accent-blue));
        border-radius: 4px;
    }
    
    /* Success/Info/Warning/Error Messages */
    .stSuccess {
        background: linear-gradient(135deg, #16a34a, #15803d);
        color: white;
        border-radius: 8px;
        padding: 1rem;
        border: none;
    }
    
    .stInfo {
        background: linear-gradient(135deg, #3b82f6, #2563eb);
        color: white;
        border-radius: 8px;
        padding: 1rem;
        border: none;
    }
    
    .stWarning {
        background: linear-gradient(135deg, #f59e0b, #d97706);
        color: white;
        border-radius: 8px;
        padding: 1rem;
        border: none;
    }
    
    .stError {
        background: linear-gradient(135deg, #dc2626, #b91c1c);
        color: white;
        border-radius: 8px;
        padding: 1rem;
        border: none;
    }
    
    /* Spinners */
    .stSpinner > div {
        border-top-color: var(--accent-purple) !important;
    }
    
    /* Checkbox & Radio */
    .stCheckbox label,
    .stRadio label {
        color: var(--text-primary);
        font-weight: 500;
    }
    
    /* Slider */
    .stSlider {
        padding: 1rem 0;
    }
    
    .stSlider [data-baseweb="slider"] {
        background: var(--bg-secondary);
    }
    
    /* Code Blocks */
    .stCodeBlock {
        background: var(--bg-primary);
        border: 1px solid var(--border-color);
        border-radius: 8px;
    }
    
    code {
        background: var(--bg-primary);
        color: #86efac;
        padding: 0.125rem 0.375rem;
        border-radius: 4px;
        font-size: 0.875rem;
    }
    
    /* Scrollbar */
    ::-webkit-scrollbar {
        width: 10px;
        height: 10px;
    }
    
    ::-webkit-scrollbar-track {
        background: var(--bg-primary);
    }
    
    ::-webkit-scrollbar-thumb {
        background: var(--bg-tertiary);
        border-radius: 5px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: var(--text-tertiary);
    }
    
    /* Custom Card Shadows */
    .card-shadow {
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.3), 0 4px 6px -2px rgba(0, 0, 0, 0.2);
    }
    
    /* Hide Streamlit Branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Responsive adjustments */
    @media (max-width: 768px) {
        .main .block-container {
            padding-left: 1rem;
            padding-right: 1rem;
        }
    }
    </style>
    """, unsafe_allow_html=True)