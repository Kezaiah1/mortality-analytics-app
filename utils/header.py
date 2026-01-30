"""
Enhanced Header Component with Modern UI/UX Features
File: utils/header.py
"""
import streamlit as st
from datetime import datetime

def initialize_header_state():
    """Initialize session state variables for header components"""
    if 'notifications' not in st.session_state:
        st.session_state.notifications = [
            {
                'id': 1,
                'title': 'Data Upload Complete',
                'message': 'Your mortality data has been processed successfully',
                'time': '5 min ago',
                'read': False,
                'icon': '✅',
                'type': 'success'
            },
            {
                'id': 2,
                'title': 'Model Training Alert',
                'message': 'Linear Regression model ready for forecasting',
                'time': '1 hour ago',
                'read': False,
                'icon': '🤖',
                'type': 'info'
            },
            {
                'id': 3,
                'title': 'System Update',
                'message': 'New features available in v1.0.1',
                'time': '2 hours ago',
                'read': True,
                'icon': '🔔',
                'type': 'update'
            }
        ]
    
    if 'show_notifications_panel' not in st.session_state:
        st.session_state.show_notifications_panel = False
    
    if 'show_profile_menu' not in st.session_state:
        st.session_state.show_profile_menu = False
    
    if 'show_settings_menu' not in st.session_state:
        st.session_state.show_settings_menu = False
    
    if 'theme_mode' not in st.session_state:
        st.session_state.theme_mode = 'dark'
    
    if 'search_query' not in st.session_state:
        st.session_state.search_query = ''
    
    if 'language' not in st.session_state:
        st.session_state.language = 'English'
    
    if 'user_role' not in st.session_state:
        st.session_state.user_role = 'Administrator'


def get_unread_notifications_count():
    """Get count of unread notifications"""
    if 'notifications' in st.session_state:
        return sum(1 for n in st.session_state.notifications if not n['read'])
    return 0


def render_enhanced_header():
    """Render the enhanced header with all modern features"""
    
    # Initialize state
    initialize_header_state()
    
    # Inject custom CSS for header
    st.markdown("""
    <style>
    /* Hide default Streamlit header */
    header[data-testid="stHeader"] {
        display: none;
    }
    
    /* Enhanced Header Container */
    .enhanced-header-container {
        background: linear-gradient(135deg, #1f2937 0%, #111827 100%);
        border-bottom: 1px solid #374151;
        padding: 0;
        margin: -6rem -1rem 2rem -1rem;
        position: sticky;
        top: 0;
        z-index: 1000;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.3);
    }
    
    .header-top-bar {
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 1rem 2rem;
        gap: 2rem;
        flex-wrap: wrap;
    }
    
    .header-logo-section {
        display: flex;
        align-items: center;
        gap: 0.75rem;
        min-width: 250px;
    }
    
    .header-logo-icon {
        font-size: 2rem;
        filter: drop-shadow(0 2px 4px rgba(0,0,0,0.3));
    }
    
    .header-logo-text h2 {
        color: white;
        font-size: 1.25rem;
        font-weight: 700;
        margin: 0;
        line-height: 1.2;
    }
    
    .header-logo-text p {
        color: #9ca3af;
        font-size: 0.75rem;
        margin: 0.25rem 0 0 0;
    }
    
    .header-center-section {
        flex: 1;
        max-width: 600px;
        min-width: 300px;
    }
    
    .header-right-section {
        display: flex;
        align-items: center;
        gap: 0.75rem;
        flex-wrap: wrap;
    }
    
    .status-indicator {
        display: flex;
        align-items: center;
        gap: 0.5rem;
        background: #374151;
        border: 1px solid #4b5563;
        border-radius: 8px;
        padding: 0.5rem 1rem;
    }
    
    .status-dot {
        width: 8px;
        height: 8px;
        border-radius: 50%;
        background: #22c55e;
        animation: pulse-dot 2s infinite;
    }
    
    @keyframes pulse-dot {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.5; }
    }
    
    .status-text {
        color: #9ca3af;
        font-size: 0.875rem;
        font-weight: 500;
    }
    
    /* Breadcrumb Navigation */
    .breadcrumb-bar {
        background: #1f2937;
        border-top: 1px solid #374151;
        padding: 0.75rem 2rem;
        display: flex;
        align-items: center;
        gap: 0.5rem;
        font-size: 0.875rem;
        flex-wrap: wrap;
    }
    
    .breadcrumb-item {
        color: #9ca3af;
        text-decoration: none;
        transition: color 0.2s;
    }
    
    .breadcrumb-item:hover {
        color: #a855f7;
    }
    
    .breadcrumb-separator {
        color: #4b5563;
        margin: 0 0.25rem;
    }
    
    .breadcrumb-current {
        color: white;
        font-weight: 600;
    }
    
    /* Notification Badge */
    .notification-badge {
        position: absolute;
        top: -6px;
        right: -6px;
        background: linear-gradient(135deg, #dc2626, #b91c1c);
        color: white;
        border-radius: 9999px;
        font-size: 0.625rem;
        font-weight: 700;
        padding: 2px 6px;
        min-width: 18px;
        text-align: center;
        box-shadow: 0 2px 4px rgba(0,0,0,0.3);
    }
    
    /* Dropdown Panels */
    .dropdown-panel {
        background: #1f2937;
        border: 1px solid #374151;
        border-radius: 12px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.5);
        animation: slideDown 0.2s ease-out;
    }
    
    @keyframes slideDown {
        from {
            opacity: 0;
            transform: translateY(-10px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    .dropdown-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 1rem;
    }
    
    .dropdown-title {
        color: white;
        font-size: 1.125rem;
        font-weight: 700;
        margin: 0;
    }
    
    .notification-item {
        background: #374151;
        padding: 1rem;
        border-radius: 8px;
        margin-bottom: 0.75rem;
        transition: all 0.2s;
        cursor: pointer;
    }
    
    .notification-item:hover {
        background: #4b5563;
        transform: translateX(4px);
    }
    
    .notification-item.read {
        opacity: 0.6;
    }
    
    .notification-header {
        display: flex;
        gap: 0.75rem;
        align-items: start;
    }
    
    .notification-icon {
        font-size: 1.5rem;
        flex-shrink: 0;
    }
    
    .notification-content {
        flex: 1;
    }
    
    .notification-title {
        color: white;
        font-weight: 600;
        font-size: 0.875rem;
        margin: 0 0 0.25rem 0;
    }
    
    .notification-message {
        color: #9ca3af;
        font-size: 0.75rem;
        margin: 0 0 0.5rem 0;
    }
    
    .notification-time {
        color: #6b7280;
        font-size: 0.75rem;
    }
    
    /* Profile Card */
    .profile-card {
        text-align: center;
        margin-bottom: 1.5rem;
    }
    
    .profile-avatar {
        width: 64px;
        height: 64px;
        border-radius: 50%;
        background: linear-gradient(135deg, #9333ea, #7e22ce);
        display: flex;
        align-items: center;
        justify-content: center;
        margin: 0 auto 1rem auto;
        color: white;
        font-size: 2rem;
        font-weight: 700;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.3);
    }
    
    .profile-name {
        color: white;
        font-size: 1.125rem;
        font-weight: 700;
        margin: 0 0 0.25rem 0;
    }
    
    .profile-role {
        color: #9ca3af;
        font-size: 0.875rem;
        margin: 0;
    }
    
    .profile-stats {
        background: #374151;
        border-radius: 8px;
        padding: 1rem;
        margin-bottom: 1rem;
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 1rem;
    }
    
    .stat-item {
        text-align: center;
    }
    
    .stat-label {
        color: #9ca3af;
        font-size: 0.75rem;
        margin: 0;
    }
    
    .stat-value {
        color: white;
        font-size: 1.25rem;
        font-weight: 700;
        margin: 0.25rem 0 0 0;
    }
    
    /* Settings Form */
    .settings-section {
        margin-bottom: 1.5rem;
    }
    
    .settings-label {
        color: #9ca3af;
        font-size: 0.875rem;
        font-weight: 500;
        margin-bottom: 0.5rem;
        display: block;
    }
    
    /* Responsive */
    @media (max-width: 768px) {
        .header-top-bar {
            padding: 1rem;
        }
        
        .header-center-section {
            order: 3;
            width: 100%;
        }
        
        .breadcrumb-bar {
            padding: 0.75rem 1rem;
        }
    }
    </style>
    """, unsafe_allow_html=True)
    
    # Header HTML Structure
    st.markdown("""
    <div class="enhanced-header-container">
        <div class="header-top-bar">
            <!-- Logo Section -->
            <div class="header-logo-section">
                <div class="header-logo-icon">🏥</div>
                <div class="header-logo-text">
                    <h2>Mortality Analytics</h2>
                    <p>Greater Accra, Ghana</p>
                </div>
            </div>
            
            <!-- Center Section (Search placeholder) -->
            <div class="header-center-section" id="header-search-area"></div>
            
            <!-- Right Section -->
            <div class="header-right-section">
                <div class="status-indicator">
                    <div class="status-dot"></div>
                    <span class="status-text">Online</span>
                </div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Interactive Components Row
    col_search, col_spacer, col_icons = st.columns([4, 1, 4])
    
    # Search Bar
    with col_search:
        search_query = st.text_input(
            "Search",
            placeholder="🔍 Search across all pages...",
            key="global_search_input",
            label_visibility="collapsed"
        )
        
        if search_query:
            st.session_state.search_query = search_query
            with st.container():
                st.markdown("""
                <div style="background: #1f2937; 
                            border: 1px solid #374151; 
                            border-radius: 8px; 
                            padding: 1rem;
                            margin-top: -0.5rem;">
                    <p style="color: #9ca3af; font-size: 0.875rem; margin: 0;">
                        🔍 Searching for: <strong style="color: white;">{}</strong>
                    </p>
                    <p style="color: #6b7280; font-size: 0.75rem; margin: 0.5rem 0 0 0;">
                        Results: Data Upload, EDA, Model Training pages
                    </p>
                </div>
                """.format(search_query), unsafe_allow_html=True)
    
    # Action Icons
    with col_icons:
        icon_cols = st.columns(5)
        
        # Notifications Button
        with icon_cols[0]:
            unread_count = get_unread_notifications_count()
            notif_container = st.container()
            
            if st.button("🔔", key="notifications_btn", help="Notifications", use_container_width=True):
                st.session_state.show_notifications_panel = not st.session_state.show_notifications_panel
                st.session_state.show_profile_menu = False
                st.session_state.show_settings_menu = False
            
            if unread_count > 0:
                notif_container.markdown(f"""
                <div style="position: relative; margin-top: -3.5rem; pointer-events: none;">
                    <span class="notification-badge">{unread_count}</span>
                </div>
                """, unsafe_allow_html=True)
        
        # Theme Toggle
        with icon_cols[1]:
            theme_icon = "🌙" if st.session_state.theme_mode == 'dark' else "☀️"
            if st.button(theme_icon, key="theme_toggle_btn", help="Toggle Theme", use_container_width=True):
                st.session_state.theme_mode = 'light' if st.session_state.theme_mode == 'dark' else 'dark'
                st.success(f"Theme switched to {st.session_state.theme_mode} mode!")
        
        # Settings
        with icon_cols[2]:
            if st.button("⚙️", key="settings_btn", help="Settings", use_container_width=True):
                st.session_state.show_settings_menu = not st.session_state.show_settings_menu
                st.session_state.show_notifications_panel = False
                st.session_state.show_profile_menu = False
        
        # Quick Actions
        with icon_cols[3]:
            if st.button("⚡", key="quick_actions_btn", help="Quick Actions", use_container_width=True):
                st.info("Quick Actions: Upload Data | Train Model | Generate Forecast")
        
        # Profile Menu
        with icon_cols[4]:
            if st.button("👤", key="profile_btn", help="Profile", use_container_width=True):
                st.session_state.show_profile_menu = not st.session_state.show_profile_menu
                st.session_state.show_notifications_panel = False
                st.session_state.show_settings_menu = False
    
    # Render Active Panels
    if st.session_state.show_notifications_panel:
        render_notifications_panel()
    
    if st.session_state.show_settings_menu:
        render_settings_menu()
    
    if st.session_state.show_profile_menu:
        render_profile_menu()
    
    # Breadcrumb Navigation
    render_breadcrumb_navigation()


def render_notifications_panel():
    """Render the notifications dropdown panel"""
    st.markdown('<div class="dropdown-panel">', unsafe_allow_html=True)
    st.markdown("""
    <div class="dropdown-header">
        <h3 class="dropdown-title">🔔 Notifications</h3>
    </div>
    """, unsafe_allow_html=True)
    
    if st.session_state.notifications:
        for notification in st.session_state.notifications[:5]:
            read_class = "read" if notification['read'] else ""
            st.markdown(f"""
            <div class="notification-item {read_class}">
                <div class="notification-header">
                    <span class="notification-icon">{notification['icon']}</span>
                    <div class="notification-content">
                        <h4 class="notification-title">{notification['title']}</h4>
                        <p class="notification-message">{notification['message']}</p>
                        <span class="notification-time">{notification['time']}</span>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("✓ Mark All Read", use_container_width=True):
                for notification in st.session_state.notifications:
                    notification['read'] = True
                st.success("All notifications marked as read!")
                st.rerun()
        with col2:
            if st.button("📋 View All", use_container_width=True):
                st.info("Opening all notifications...")
    else:
        st.info("📭 No notifications")
    
    st.markdown('</div>', unsafe_allow_html=True)


def render_settings_menu():
    """Render the settings dropdown menu"""
    st.markdown('<div class="dropdown-panel">', unsafe_allow_html=True)
    st.markdown('<h3 class="dropdown-title">⚙️ Settings</h3>', unsafe_allow_html=True)
    
    # Language Selector
    st.markdown('<label class="settings-label">🌐 Language</label>', unsafe_allow_html=True)
    st.selectbox(
        "Language",
        ["English", "French", "Spanish", "Arabic"],
        key="language_selector",
        label_visibility="collapsed"
    )
    
    # Timezone
    st.markdown('<label class="settings-label">🕐 Timezone</label>', unsafe_allow_html=True)
    st.selectbox(
        "Timezone",
        ["GMT", "GMT+1 (Accra)", "EST", "PST"],
        index=1,
        key="timezone_selector",
        label_visibility="collapsed"
    )
    
    # Export Preferences
    st.markdown('<label class="settings-label">📤 Default Export Formats</label>', unsafe_allow_html=True)
    st.multiselect(
        "Export Formats",
        ["CSV", "Excel", "PDF", "JSON"],
        default=["CSV", "Excel"],
        key="export_formats",
        label_visibility="collapsed"
    )
    
    # Accessibility Options
    st.markdown('<label class="settings-label">♿ Accessibility</label>', unsafe_allow_html=True)
    st.checkbox("High Contrast Mode", key="high_contrast")
    st.checkbox("Screen Reader Support", key="screen_reader")
    
    if st.button("💾 Save Settings", type="primary", use_container_width=True):
        st.success("✅ Settings saved successfully!")
        st.session_state.show_settings_menu = False
        st.rerun()
    
    st.markdown('</div>', unsafe_allow_html=True)


def render_profile_menu():
    """Render the profile dropdown menu"""
    username = st.session_state.get('username', 'Admin')
    user_role = st.session_state.get('user_role', 'Administrator')
    
    st.markdown(f"""
    <div class="dropdown-panel">
        <div class="profile-card">
            <div class="profile-avatar">{username[0].upper()}</div>
            <h3 class="profile-name">{username}</h3>
            <p class="profile-role">{user_role}</p>
        </div>
        
        <div class="profile-stats">
            <div class="stat-item">
                <p class="stat-label">Sessions</p>
                <p class="stat-value">42</p>
            </div>
            <div class="stat-item">
                <p class="stat-label">Models Trained</p>
                <p class="stat-value">8</p>
            </div>
        </div>
    """, unsafe_allow_html=True)
    
    if st.button("👤 View Profile", use_container_width=True):
        st.info("Opening profile page...")
    
    if st.button("🎨 Preferences", use_container_width=True):
        st.info("Opening preferences...")
    
    if st.button("🚪 Logout", use_container_width=True, type="primary"):
        st.session_state.authenticated = False
        st.session_state.username = None
        st.success("Logged out successfully!")
        st.rerun()
    
    st.markdown('</div>', unsafe_allow_html=True)


def render_breadcrumb_navigation():
    """Render breadcrumb navigation"""
    current_page = st.session_state.get('current_page', 'Home')
    
    breadcrumbs = {
        'Home': ['Home'],
        'Data Upload': ['Home', 'Data Upload'],
        'EDA': ['Home', 'Exploratory Analysis'],
        'Model Training': ['Home', 'Model Training'],
        'Forecasting': ['Home', 'Forecasting'],
        'Visualization': ['Home', 'Visualization'],
        'Performance': ['Home', 'Performance']
    }
    
    crumbs = breadcrumbs.get(current_page, ['Home'])
    
    breadcrumb_html = '<div class="breadcrumb-bar"><span>📍</span>'
    
    for i, crumb in enumerate(crumbs):
        if i > 0:
            breadcrumb_html += '<span class="breadcrumb-separator">›</span>'
        
        if i == len(crumbs) - 1:
            breadcrumb_html += f'<span class="breadcrumb-current">{crumb}</span>'
        else:
            breadcrumb_html += f'<a href="#" class="breadcrumb-item">{crumb}</a>'
    
    breadcrumb_html += '</div>'
    
    st.markdown(breadcrumb_html, unsafe_allow_html=True)