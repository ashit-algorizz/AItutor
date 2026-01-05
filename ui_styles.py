"""
UI Styles module for AI Teaching Assistant
Contains all custom CSS and styling configurations
"""

# Custom CSS for the application
CUSTOM_CSS = """
<style>
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 24px;
    }
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        background-color: rgba(255, 255, 255, 0.1);
        border-radius: 10px;
        padding: 10px 20px;
        color: white;
    }
    .stTabs [aria-selected="true"] {
        background-color: rgba(255, 255, 255, 0.3);
    }
    .upload-box {
        border: 2px dashed #ffffff;
        border-radius: 10px;
        padding: 40px;
        text-align: center;
        background-color: rgba(255, 255, 255, 0.1);
    }
    .doc-card {
        background-color: rgba(255, 255, 255, 0.15);
        padding: 15px;
        border-radius: 10px;
        margin: 10px 0;
        backdrop-filter: blur(10px);
    }
    .stButton>button {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 10px 30px;
        font-weight: bold;
    }
</style>
"""

# Footer HTML
FOOTER_HTML = """
<div style='text-align: center; color: rgba(255,255,255,0.7);'>
    <p>🎓 AI Teaching Assistant | Built with Streamlit & AI</p>
    <p>Upload PDFs → Generate Scripts → Create Avatars → Make Videos</p>
</div>
"""
