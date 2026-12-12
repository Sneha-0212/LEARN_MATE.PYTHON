"""
styles.py - Custom Modern CSS Styling for LearnMate
---------------------------------------------------
Implements the requested color scheme:
- Primary: Royal Blue (#2563eb, #1d4ed8)
- Secondary: Soft / Light Purple (#7c3aed, #8b5cf6, #ede9fe, #f5f3ff)
- Background: Clean White & Crisp Slate (#ffffff, #f8fafc)
- Text & Accents: Dark Slate (#0f172a, #334155)
"""

def get_custom_css():
    """
    Returns custom CSS rules injected via st.markdown.
    """
    return """
    <style>
    /* Google Fonts import */
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

    /* Global typography and root styling */
    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
    }

    /* Main Container background */
    .stApp {
        background-color: #f8fafc;
    }

    /* Top header styling */
    .lm-header {
        background: linear-gradient(135deg, #1e40af 0%, #3b82f6 50%, #7c3aed 100%);
        padding: 2.2rem 2.5rem;
        border-radius: 18px;
        color: #ffffff;
        margin-bottom: 2rem;
        box-shadow: 0 10px 25px -5px rgba(59, 130, 246, 0.25);
    }
    
    .lm-header h1 {
        font-size: 2.3rem;
        font-weight: 800;
        margin: 0;
        color: #ffffff !important;
        letter-spacing: -0.5px;
    }

    .lm-header p {
        font-size: 1.05rem;
        margin-top: 0.5rem;
        margin-bottom: 0;
        color: #e0e7ff;
        font-weight: 400;
    }

    /* Modern Card Layout */
    .lm-card {
        background-color: #ffffff;
        border-radius: 14px;
        padding: 1.5rem;
        border: 1px solid #e2e8f0;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05), 0 2px 4px -2px rgba(0, 0, 0, 0.05);
        margin-bottom: 1.25rem;
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }

    .lm-card:hover {
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.08), 0 4px 6px -4px rgba(0, 0, 0, 0.04);
    }

    /* Dashboard Metric Cards */
    .lm-metric-card {
        background: #ffffff;
        border-radius: 16px;
        padding: 1.3rem 1.4rem;
        border: 1px solid #e2e8f0;
        border-top: 4px solid #3b82f6;
        box-shadow: 0 4px 12px rgba(0,0,0,0.03);
        text-align: left;
        margin-bottom: 1rem;
    }

    .lm-metric-purple {
        border-top-color: #8b5cf6 !important;
    }

    .lm-metric-green {
        border-top-color: #10b981 !important;
    }

    .lm-metric-amber {
        border-top-color: #f59e0b !important;
    }

    .lm-metric-title {
        font-size: 0.82rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.8px;
        color: #64748b;
        margin-bottom: 0.35rem;
    }

    .lm-metric-value {
        font-size: 2rem;
        font-weight: 800;
        color: #0f172a;
        margin: 0;
        line-height: 1.1;
    }

    .lm-metric-subtext {
        font-size: 0.8rem;
        color: #94a3b8;
        margin-top: 0.35rem;
    }

    /* Badges & Pills */
    .lm-badge {
        display: inline-block;
        padding: 0.28rem 0.75rem;
        border-radius: 9999px;
        font-size: 0.75rem;
        font-weight: 600;
        letter-spacing: 0.2px;
    }

    .lm-badge-blue {
        background-color: #dbeafe;
        color: #1d4ed8;
    }

    .lm-badge-purple {
        background-color: #ede9fe;
        color: #6d28d9;
    }

    .lm-badge-green {
        background-color: #d1fae5;
        color: #047857;
    }

    .lm-badge-amber {
        background-color: #fef3c7;
        color: #b45309;
    }

    /* Feature Cards on Home Page */
    .lm-feature-card {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 14px;
        padding: 1.5rem;
        height: 100%;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.04);
        transition: all 0.25s ease;
    }

    .lm-feature-card:hover {
        border-color: #8b5cf6;
        transform: translateY(-4px);
        box-shadow: 0 12px 20px -3px rgba(139, 92, 246, 0.15);
    }

    .lm-feature-icon {
        font-size: 2rem;
        margin-bottom: 0.75rem;
        display: inline-block;
        padding: 0.6rem;
        background: #f5f3ff;
        border-radius: 12px;
    }

    .lm-feature-title {
        font-size: 1.15rem;
        font-weight: 700;
        color: #1e293b;
        margin-bottom: 0.4rem;
    }

    .lm-feature-desc {
        font-size: 0.9rem;
        color: #64748b;
        line-height: 1.5;
    }

    /* Sidebar Customization */
    section[data-testid="stSidebar"] {
        background-color: #ffffff;
        border-right: 1px solid #e2e8f0;
    }

    .lm-sidebar-logo {
        display: flex;
        align-items: center;
        gap: 0.75rem;
        padding: 0.8rem 0 1.2rem 0;
        border-bottom: 1px solid #f1f5f9;
        margin-bottom: 1rem;
    }

    .lm-sidebar-title {
        font-size: 1.25rem;
        font-weight: 800;
        background: linear-gradient(135deg, #2563eb, #7c3aed);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 0;
    }

    .lm-sidebar-tagline {
        font-size: 0.75rem;
        color: #64748b;
        margin: 0;
    }

    /* Quiz results container */
    .lm-quiz-score-box {
        background: linear-gradient(135deg, #ede9fe 0%, #dbeafe 100%);
        border: 2px solid #8b5cf6;
        border-radius: 16px;
        padding: 1.75rem;
        text-align: center;
        margin: 1.5rem 0;
    }

    .lm-quiz-score-value {
        font-size: 3.2rem;
        font-weight: 800;
        color: #5b21b6;
        margin: 0;
    }

    /* Keyword Tags */
    .lm-kw-tag {
        display: inline-block;
        background-color: #f1f5f9;
        color: #334155;
        border: 1px solid #cbd5e1;
        padding: 0.35rem 0.85rem;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 600;
        margin-right: 0.5rem;
        margin-bottom: 0.5rem;
    }

    /* Buttons Modern Look */
    .stButton>button {
        border-radius: 10px;
        font-weight: 600;
        font-size: 0.92rem;
        transition: all 0.2s ease;
        border: 1px solid transparent;
    }

    .stButton>button:hover {
        transform: translateY(-1px);
        box-shadow: 0 4px 10px rgba(59, 130, 246, 0.25);
    }
    </style>
    """
