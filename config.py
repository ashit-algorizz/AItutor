"""
Configuration module for AI Teaching Assistant
Contains all configuration constants and environment variable handling
"""
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Database Configuration
DATABASE_PATH = 'rag_database.db'

# API Keys
def get_anthropic_api_key():
    """Get Anthropic API key from environment variables"""
    return os.environ.get("ANTHROPIC_API_KEY", "")

def get_openai_api_key():
    """Get OpenAI API key from environment variables"""
    return os.environ.get("OPENAI_API_KEY", "")

def get_azure_openai_api_key():
    """Get Azure OpenAI API key from environment variables"""
    return os.environ.get("AZURE_OPENAI_API_KEY", "")

def get_azure_openai_endpoint():
    """Get Azure OpenAI endpoint from environment variables"""
    return os.environ.get("AZURE_OPENAI_ENDPOINT", "")

def get_azure_openai_deployment():
    """Get Azure OpenAI deployment name from environment variables"""
    return os.environ.get("AZURE_OPENAI_DEPLOYMENT", "gpt-4")

def get_azure_openai_api_version():
    """Get Azure OpenAI API version from environment variables"""
    return os.environ.get("AZURE_OPENAI_API_VERSION", "2024-02-15-preview")

# LLM Model Configuration
ANTHROPIC_MODEL = "claude-sonnet-4-20250514"
OPENAI_MODEL = "gpt-4"
MAX_TOKENS = 2000

# Streamlit Page Configuration
PAGE_CONFIG = {
    "page_title": "AI Teaching Assistant",
    "page_icon": "🎓",
    "layout": "wide",
    "initial_sidebar_state": "expanded"
}

# LLM Providers
LLM_PROVIDERS = {
    "Anthropic (Claude)": "anthropic",
    "OpenAI (GPT)": "openai",
    "Azure OpenAI": "azure_openai"
}
