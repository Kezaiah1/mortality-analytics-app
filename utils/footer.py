"""
Enhanced Footer Component with Modern UI/UX Features
File: utils/footer.py
"""
import streamlit as st
from datetime import datetime

def initialize_footer_state():
    """Initialize session state for footer components"""
    if 'newsletter_email' not in st.session_state:
        st.session_state.newsletter_email = ''
    
    if 'show_chat_widget' not in st.session_state:
        st.session_state.show_chat_widget = False
    
    if 'selected_language' not in st.session_state:
        st.session_state.selected_language = 'English'
    
    if 'show_accessibility_menu' not in st.session_state:
        st.session_state.show_accessibility_menu = False
    
    if 'chat_messages' not in st.session_state:
        st.session_state.chat_messages = [
            {'sender': 'support', 'message': 'Hello! How can we help you today?', 'time': 'Just now'}
        ]


def render_enhanced_footer():
    """Render the enhanced footer with all modern features"""
    
    initialize_footer_state()
    
    # Inject Footer CSS
    st.markdown("""
    <style>
    /* Footer Container */
    .enhanced-footer-container {
        background: #111827;
        border-top: 1px solid #374151;
        margin: 4rem -1rem -1rem -1rem;
        padding: 0;
    }
    
    .footer-main-content {
        padding: 3rem 2rem 2rem 2rem;
        max-width: 1400px;
        margin: 0 auto;
    }
    
    .footer-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
        gap: 2rem;
        margin-bottom: 2rem;
    }
    
    .footer-column h4 {
        color: white;
        font-size: 1rem;
        font-weight: 700;
        margin: 0 0 1rem 0;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    
    .footer-column p {
        color: #9ca3af;
        font-size: 0.875rem;
        line-height: 1.6;
        margin: 0 0 1rem 0;
    }
    
    .footer-column ul {
        list-style: none;
        padding: 0;
        margin: 0;
    }
    
    .footer-column li {
        margin-bottom: 0.75rem;
    }
    
    .footer-link {
        color: #9ca3af;
        text-decoration: none;
        font-size: 0.875rem;
        transition: all 0.2s;
        display: inline-flex;
        align-items: center;
        gap: 0.5rem;
    }
    
    .footer-link:hover {
        color: #a855f7;
        transform: translateX(2px);
    }
    
    .footer-version-info {
        color: #6b7280;
        font-size: 0.75rem;
        margin-top: 1rem;
        padding-top: 1rem;
        border-top: 1px solid #374151;
    }
    
    .social-links-grid {
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 0.75rem;
        margin-top: 1rem;
    }
    
    .social-icon-btn {
        width: 40px;
        height: 40px;
        border-radius: 8px;
        background: #374151;
        border: 1px solid #4b5563;
        display: flex;
        align-items: center;
        justify-content: center;
        color: #9ca3af;
        text-decoration: none;
        font-size: 1.25rem;
        transition: all 0.2s;
        cursor: pointer;
    }
    
    .social-icon-btn:hover {
        background: #4b5563;
        color: white;
        transform: translateY(-2px);
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.3);
    }
    
    .footer-divider {
        border-top: 1px solid #374151;
        margin: 2rem 0;
    }
    
    .footer-newsletter-section {
        max-width: 600px;
        margin: 0 auto;
        text-align: center;
        padding: 2rem 0;
    }
    
    .newsletter-title {
        color: white;
        font-size: 1.25rem;
        font-weight: 700;
        margin: 0 0 0.5rem 0;
    }
    
    .newsletter-description {
        color: #9ca3af;
        font-size: 0.875rem;
        margin: 0 0 1.5rem 0;
    }
    
    .footer-bottom-bar {
        padding: 1.5rem 2rem;
        max-width: 1400px;
        margin: 0 auto;
        display: flex;
        justify-content: space-between;
        align-items: center;
        flex-wrap: wrap;
        gap: 1rem;
    }
    
    .footer-copyright {
        color: #6b7280;
        font-size: 0.875rem;
    }
    
    .footer-legal-links {
        display: flex;
        gap: 1.5rem;
        flex-wrap: wrap;
    }
    
    .footer-legal-link {
        color: #6b7280;
        text-decoration: none;
        font-size: 0.875rem;
        transition: color 0.2s;
    }
    
    .footer-legal-link:hover {
        color: #9ca3af;
    }
    
    .footer-tech-badge {
        color: #6b7280;
        font-size: 0.75rem;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    
    /* Back to Top Button */
    .back-to-top-button {
        position: fixed;
        bottom: 2rem;
        right: 2rem;
        width: 3rem;
        height: 3rem;
        background: linear-gradient(135deg, #9333ea, #7e22ce);
        color: white;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.5rem;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.3);
        cursor: pointer;
        transition: all 0.2s;
        z-index: 999;
        text-decoration: none;
        border: none;
    }
    
    .back-to-top-button:hover {
        transform: translateY(-2px);
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.4);
    }
    
    /* Chat Widget Button */
    .chat-widget-button {
        position: fixed;
        bottom: 6rem;
        right: 2rem;
        width: 3.5rem;
        height: 3.5rem;
        background: linear-gradient(135deg, #3b82f6, #2563eb);
        color: white;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.75rem;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.3);
        cursor: pointer;
        transition: all 0.2s;
        z-index: 999;
        border: none;
    }
    
    .chat-widget-button:hover {
        transform: scale(1.1);
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.4);
    }
    
    /* Chat Widget Panel */
    .chat-widget-panel {
        position: fixed;
        bottom: 11rem;
        right: 2rem;
        width: 350px;
        background: #1f2937;
        border: 1px solid #374151;
        border-radius: 12px;
        box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.5);
        z-index: 998;
        animation: slideUp 0.3s ease-out;
    }
    
    @keyframes slideUp {
        from {
            opacity: 0;
            transform: translateY(20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    .chat-widget-header {
        background: linear-gradient(135deg, #3b82f6, #2563eb);
        padding: 1rem;
        border-radius: 12px 12px 0 0;
    }
    
    .chat-widget-title {
        color: white;
        font-weight: 700;
        margin: 0;
        font-size: 1rem;
        display: flex;
        justify-content: space-between;
        align-items: center;
    }
    
    .chat-widget-subtitle {
        color: #dbeafe;
        font-size: 0.75rem;
        margin: 0.5rem 0 0 0;
    }
    
    .chat-widget-body {
        padding: 1rem;
        max-height: 300px;
        overflow-y: auto;
    }
    
    .chat-message {
        background: #374151;
        border-radius: 8px;
        padding: 0.75rem;
        margin-bottom: 0.75rem;
    }
    
    .chat-sender {
        color: white;
        font-size: 0.875rem;
        font-weight: 600;
        margin: 0 0 0.25rem 0;
    }
    
    .chat-text {
        color: #9ca3af;
        font-size: 0.75rem;
        margin: 0;
    }
    
    .chat-time {
        color: #6b7280;
        font-size: 0.625rem;
        margin-top: 0.5rem;
    }
    
    .accessibility-panel {
        background: #1f2937;
        border: 1px solid #374151;
        border-radius: 12px;
        padding: 1.5rem;
        margin-top: 1rem;
    }
    
    .accessibility-title {
        color: white;
        font-size: 1rem;
        font-weight: 700;
        margin: 0 0 1rem 0;
    }
    
    /* Responsive */
    @media (max-width: 768px) {
        .footer-grid {
            grid-template-columns: 1fr;
        }
        
        .footer-bottom-bar {
            flex-direction: column;
            text-align: center;
        }
        
        .back-to-top-button,
        .chat-widget-button {
            bottom: 1rem;
            right: 1rem;
        }
        
        .chat-widget-panel {
            width: calc(100vw - 2rem);
            right: 1rem;
            bottom: 6rem;
        }
    }
    </style>
    """, unsafe_allow_html=True)
    
    # Footer Main Content
    st.markdown("""
    <div class="enhanced-footer-container">
        <div class="footer-main-content">
            <div class="footer-grid">
                <!-- Column 1: About -->
                <div class="footer-column">
                    <h4>🏥 About Mortality Analytics</h4>
                    <p>
                        Advanced mortality data analysis platform for healthcare professionals, 
                        researchers, and insurance specialists in Greater Accra, Ghana.
                    </p>
                    <div class="footer-version-info">
                        <strong>Version:</strong> 1.0.0<br>
                        <strong>Last Updated:</strong> January 2026<br>
                        <strong>Build:</strong> 2026.01.20
                    </div>
                    <div class="social-links-grid">
                        <a href="#" class="social-icon-btn" title="Twitter">🐦</a>
                        <a href="#" class="social-icon-btn" title="LinkedIn">💼</a>
                        <a href="#" class="social-icon-btn" title="GitHub">🔗</a>
                        <a href="#" class="social-icon-btn" title="Email">✉️</a>
                    </div>
                </div>
                
                <!-- Column 2: Quick Links -->
                <div class="footer-column">
                    <h4>🔗 Quick Navigation</h4>
                    <ul>
                        <li><a href="#" class="footer-link">📤 Data Upload</a></li>
                        <li><a href="#" class="footer-link">📊 Exploratory Analysis</a></li>
                        <li><a href="#" class="footer-link">🤖 Model Training</a></li>
                        <li><a href="#" class="footer-link">🔮 Forecasting</a></li>
                        <li><a href="#" class="footer-link">📈 Visualization</a></li>
                        <li><a href="#" class="footer-link">⚡ Performance Metrics</a></li>
                    </ul>
                </div>
                
                <!-- Column 3: Resources -->
                <div class="footer-column">
                    <h4>📚 Resources & Documentation</h4>
                    <ul>
                        <li><a href="#" class="footer-link">📖 User Documentation</a></li>
                        <li><a href="#" class="footer-link">🎓 Getting Started Guide</a></li>
                        <li><a href="#" class="footer-link">🎥 Video Tutorials</a></li>
                        <li><a href="#" class="footer-link">❓ FAQ</a></li>
                        <li><a href="#" class="footer-link">📡 API Documentation</a></li>
                        <li><a href="#" class="footer-link">💬 Community Forum</a></li>
                    </ul>
                </div>
                
                <!-- Column 4: Contact -->
                <div class="footer-column">
                    <h4>📞 Contact & Support</h4>
                    <ul>
                        <li>
                            <a href="mailto:support@mortality-analytics.gh" class="footer-link">
                                📧 support@mortality-analytics.gh
                            </a>
                        </li>
                        <li>
                            <a href="tel:+233501234567" class="footer-link">
                                📞 +233 50 123 4567
                            </a>
                        </li>
                        <li>
                            <span class="footer-link">
                                📍 Independence Avenue, Accra
                            </span>
                        </li>
                        <li>
                            <span class="footer-link">
                                🕐 Mon-Fri: 8:00 AM - 6:00 PM GMT
                            </span>
                        </li>
                        <li>
                            <a href="#" class="footer-link">
                                💬 Live Chat Support
                            </a>
                        </li>
                    </ul>
                </div>
            </div>
    """, unsafe_allow_html=True)
    
    # Newsletter Signup Section
    st.markdown('<div class="footer-divider"></div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="footer-newsletter-section">
        <h4 class="newsletter-title">📬 Stay Updated with Latest Insights</h4>
        <p class="newsletter-description">
            Subscribe to our newsletter for mortality analytics updates, research findings, and platform news
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        newsletter_col1, newsletter_col2 = st.columns([3, 1])
        with newsletter_col1:
            newsletter_email = st.text_input(
                "Email",
                placeholder="Enter your email address",
                key="newsletter_email_input",
                label_visibility="collapsed"
            )
        with newsletter_col2:
            if st.button("Subscribe", type="primary", use_container_width=True, key="newsletter_subscribe"):
                if newsletter_email and '@' in newsletter_email:
                    st.success("✅ Thank you for subscribing!")
                    st.session_state.newsletter_email = newsletter_email
                else:
                    st.error("Please enter a valid email address")
    
    # Language & Accessibility Section
    st.markdown('<div class="footer-divider"></div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div style="text-align: center; padding: 1rem 0;">
            <p style="color: #9ca3af; font-size: 0.875rem; margin: 0 0 0.75rem 0; font-weight: 600;">
                🌐 Language / Langue / Idioma
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        language = st.selectbox(
            "Select Language",
            ["English", "Français", "Español", "العربية", "中文"],
            key="footer_language_selector",
            label_visibility="collapsed"
        )
        st.session_state.selected_language = language
    
    with col2:
        st.markdown("""
        <div style="text-align: center; padding: 1rem 0;">
            <p style="color: #9ca3af; font-size: 0.875rem; margin: 0 0 0.75rem 0; font-weight: 600;">
                ♿ Accessibility Options
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("⚙️ Configure Accessibility", use_container_width=True, key="accessibility_toggle"):
            st.session_state.show_accessibility_menu = not st.session_state.show_accessibility_menu
    
    # Accessibility Panel
    if st.session_state.show_accessibility_menu:
        st.markdown('<div class="accessibility-panel">', unsafe_allow_html=True)
        st.markdown('<h4 class="accessibility-title">♿ Accessibility Settings</h4>', unsafe_allow_html=True)
        
        acc_col1, acc_col2 = st.columns(2)
        with acc_col1:
            st.checkbox("🔆 High Contrast Mode", key="footer_high_contrast")
            st.checkbox("📏 Large Text Size", key="footer_large_text")
            st.checkbox("⌨️ Keyboard Navigation", key="footer_keyboard_nav")
        with acc_col2:
            st.checkbox("🔊 Screen Reader", key="footer_screen_reader")
            st.checkbox("🎯 Focus Indicators", key="footer_focus_indicators")
            st.checkbox("⏸️ Reduce Motion", key="footer_reduce_motion")
        
        if st.button("💾 Save Accessibility Settings", type="primary", use_container_width=True):
            st.success("✅ Accessibility settings saved!")
            st.session_state.show_accessibility_menu = False
            st.rerun()
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Footer Bottom Bar
    st.markdown(f"""
        <div class="footer-divider"></div>
        <div class="footer-bottom-bar">
            <div class="footer-copyright">
                © 2024-{datetime.now().year} Mortality Analytics System. All rights reserved.
            </div>
            
            <div class="footer-legal-links">
                <a href="#" class="footer-legal-link">Privacy Policy</a>
                <a href="#" class="footer-legal-link">Terms of Service</a>
                <a href="#" class="footer-legal-link">Data Protection</a>
                <a href="#" class="footer-legal-link">Cookie Policy</a>
                <a href="#" class="footer-legal-link">Accessibility Statement</a>
            </div>
            
            <div class="footer-tech-badge">
                <span style="color: #a855f7;">⚡</span>
                Powered by Python, Streamlit & Machine Learning
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Floating Buttons
    render_floating_buttons()


def render_floating_buttons():
    """Render floating action buttons (Back to Top & Chat)"""
    
    # Back to Top Button
    st.markdown("""
    <a href="#" class="back-to-top-button" title="Back to Top" onclick="window.scrollTo({top: 0, behavior: 'smooth'}); return false;">
        ↑
    </a>
    """, unsafe_allow_html=True)
    
    # Chat Widget Button & Panel
    chat_col1, chat_col2 = st.columns([8, 1])
    
    with chat_col2:
        if st.button("💬", key="chat_widget_toggle", help="Live Chat Support"):
            st.session_state.show_chat_widget = not st.session_state.show_chat_widget
    
    if st.session_state.show_chat_widget:
        render_chat_widget()


def render_chat_widget():
    """Render the live chat support widget"""
    
    st.markdown("""
    <div class="chat-widget-panel">
        <div class="chat-widget-header">
            <h4 class="chat-widget-title">
                💬 Live Support
                <span style="font-size: 0.875rem; cursor: pointer;">✕</span>
            </h4>
            <p class="chat-widget-subtitle">We typically reply in a few minutes</p>
        </div>
        <div class="chat-widget-body">
    """, unsafe_allow_html=True)
    
    # Display chat messages
    for msg in st.session_state.chat_messages:
        sender_name = "Support Team" if msg['sender'] == 'support' else "You"
        st.markdown(f"""
        <div class="chat-message">
            <p class="chat-sender">{sender_name}</p>
            <p class="chat-text">{msg['message']}</p>
            <p class="chat-time">{msg['time']}</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Chat Input
    chat_input = st.text_input(
        "Message",
        placeholder="Type your message...",
        key="chat_message_input",
        label_visibility="collapsed"
    )
    
    if chat_input:
        st.session_state.chat_messages.append({
            'sender': 'user',
            'message': chat_input,
            'time': 'Just now'
        })
        st.session_state.chat_messages.append({
            'sender': 'support',
            'message': 'Thank you for your message! A support agent will respond shortly.',
            'time': 'Just now'
        })
        st.rerun()
    
    st.markdown('</div>', unsafe_allow_html=True)