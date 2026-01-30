"""
Permanent Header and Footer Components for Mortality Analytics System
"""
import streamlit as st
from datetime import datetime


_HEADER_CSS = """
<style>
.mha-header {
    background: linear-gradient(135deg, #1f2937 0%, #111827 100%);
    padding: 1.25rem;
    border-radius: 8px;
    color: #fff;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.4);
    margin: -1rem -1rem 2rem -1rem;
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 1rem;
}
.mha-header-title {
    font-size: 1.5rem;
    font-weight: 700;
    color: #a855f7;
    margin: 0;
}
.mha-header-sub {
    color: #9ca3af;
    font-size: 0.875rem;
    margin: 0.25rem 0 0 0;
}
.mha-header-breadcrumb {
    color: #6b7280;
    font-size: 0.875rem;
}
.mha-header-breadcrumb a {
    color: #a855f7;
    text-decoration: none;
}
.mha-header-breadcrumb a:hover {
    text-decoration: underline;
}
@media (max-width: 768px) {
    .mha-header {
        flex-direction: column;
        align-items: flex-start;
    }
}
</style>
"""

_FOOTER_CSS = """
<style>
.mha-footer {
    background: linear-gradient(180deg, #111827 0%, #0f1724 100%);
    color: #d1d5db;
    padding: 3rem 1.5rem;
    border-top: 1px solid #374151;
    border-radius: 8px;
    margin-top: 4rem;
}
.mha-footer-title {
    color: #fff;
    font-weight: 700;
    font-size: 1rem;
    margin: 0 0 1rem 0;
}
.mha-footer-link {
    color: #a855f7;
    text-decoration: none;
    display: inline-block;
    margin: 0.5rem 0;
}
.mha-footer-link:hover {
    color: #c084fc;
    text-decoration: underline;
}
.mha-footer-section {
    margin-bottom: 2rem;
}
.mha-footer-divider {
    border-top: 1px solid #374151;
    margin: 2rem 0;
}
.mha-footer-bottom {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 1rem;
    color: #9ca3af;
    font-size: 0.875rem;
    margin-top: 2rem;
}
.mha-footer-social {
    display: flex;
    gap: 1rem;
}
.mha-footer-social a {
    color: #a855f7;
    text-decoration: none;
    font-weight: 500;
}
.mha-footer-social a:hover {
    color: #c084fc;
}
@media (max-width: 768px) {
    .mha-footer {
        padding: 2rem 1rem;
    }
    .mha-footer-bottom {
        flex-direction: column;
        align-items: flex-start;
    }
}
</style>
"""


def render_header(breadcrumb: str = "Home"):
    """
    Render a professional header with breadcrumb navigation.
    
    Args:
        breadcrumb (str): Breadcrumb text, e.g., "Home / Dashboard"
    """
    st.markdown(_HEADER_CSS, unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown(
            f"""
            <div class="mha-header">
                <div>
                    <div class="mha-header-title">🏥 Mortality Analytics</div>
                    <div class="mha-header-sub">Advanced Analytics for Greater Accra, Ghana</div>
                    <div class="mha-header-breadcrumb">{breadcrumb}</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
    
    with col2:
        # System status badge
        online = st.session_state.get('sys_online', True)
        status_color = "#10b981" if online else "#ef4444"
        status_text = "● Online" if online else "● Offline"
        st.markdown(
            f"""
            <div style="text-align: right; color: {status_color}; font-weight: 600; margin-top: 1.5rem;">
                {status_text}
            </div>
            """,
            unsafe_allow_html=True
        )


def render_footer():
    """
    Render a professional footer with multiple sections.
    """
    st.markdown(_FOOTER_CSS, unsafe_allow_html=True)
    
    st.markdown('<div class="mha-footer">', unsafe_allow_html=True)
    
    # Four-column footer layout
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(
            """
            <div class="mha-footer-section">
                <div class="mha-footer-title">About</div>
                <p style="color: #9ca3af; font-size: 0.875rem; margin: 0;">
                    Smart Analytics System for Mortality Prediction in Greater Accra, Ghana. 
                    Built for health officials and researchers.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )
    
    with col2:
        st.markdown(
            """
            <div class="mha-footer-section">
                <div class="mha-footer-title">Quick Links</div>
                <a href="#" class="mha-footer-link">Home</a><br>
                <a href="#" class="mha-footer-link">Data Upload</a><br>
                <a href="#" class="mha-footer-link">Forecasting</a><br>
                <a href="#" class="mha-footer-link">Support</a>
            </div>
            """,
            unsafe_allow_html=True
        )
    
    with col3:
        st.markdown(
            """
            <div class="mha-footer-section">
                <div class="mha-footer-title">Resources</div>
                <a href="#" class="mha-footer-link">Documentation</a><br>
                <a href="#" class="mha-footer-link">User Guide</a><br>
                <a href="#" class="mha-footer-link">API Docs</a><br>
                <a href="#" class="mha-footer-link">FAQ</a>
            </div>
            """,
            unsafe_allow_html=True
        )
    
    with col4:
        st.markdown(
            """
            <div class="mha-footer-section">
                <div class="mha-footer-title">Contact</div>
                <p style="color: #9ca3af; font-size: 0.875rem; margin: 0.5rem 0;">
                    📧 support@mortanalytics.local
                </p>
                <p style="color: #9ca3af; font-size: 0.875rem; margin: 0.5rem 0;">
                    📱 +233 20 000 0000
                </p>
                <div class="mha-footer-social" style="margin-top: 0.5rem;">
                    <a href="#">Twitter</a> | 
                    <a href="#">LinkedIn</a> | 
                    <a href="#">GitHub</a>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
    
    # Divider
    st.markdown('<div class="mha-footer-divider"></div>', unsafe_allow_html=True)
    
    # Bottom section: Legal, version, newsletter
    col1, col2, col3 = st.columns([1.5, 1.5, 1])
    
    with col1:
        st.markdown(
            """
            <div style="font-size: 0.875rem; color: #9ca3af;">
                <a href="#" style="color: #a855f7; text-decoration: none;">Privacy Policy</a> | 
                <a href="#" style="color: #a855f7; text-decoration: none;">Terms of Service</a> | 
                <a href="#" style="color: #a855f7; text-decoration: none;">GDPR</a>
            </div>
            """,
            unsafe_allow_html=True
        )
    
    with col2:
        # Newsletter signup
        with st.form("footer_newsletter", clear_on_submit=True):
            email = st.text_input(
                "Subscribe to updates",
                placeholder="your@email.com",
                label_visibility="collapsed"
            )
            submitted = st.form_submit_button("Subscribe", use_container_width=True)
            if submitted and email:
                st.session_state.footer_news = email
                st.success("✓ Subscribed!")
    
    with col3:
        # Language selector
        lang = st.selectbox(
            "Language",
            options=["English", "Twi", "French"],
            label_visibility="collapsed",
            key="footer_lang"
        )
    
    # Footer bottom info
    st.markdown(
        f"""
        <div class="mha-footer-bottom">
            <div>
                <strong>Version 1.0.0</strong> • 
                <span>Last Updated: {datetime.now().strftime('%Y-%m-%d')}</span>
            </div>
            <div style="text-align: right;">
                © 2024 Mortality Analytics System | Greater Accra, Ghana
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    st.markdown('</div>', unsafe_allow_html=True)
