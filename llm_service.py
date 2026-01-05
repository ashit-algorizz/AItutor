"""
LLM Service module for AI Teaching Assistant
Provides unified interface for multiple LLM providers (Anthropic Claude, OpenAI GPT, and Azure OpenAI)
"""
import anthropic
from openai import OpenAI, AzureOpenAI
from config import (
    get_anthropic_api_key,
    get_openai_api_key,
    get_azure_openai_api_key,
    get_azure_openai_endpoint,
    get_azure_openai_deployment,
    get_azure_openai_api_version,
    ANTHROPIC_MODEL,
    OPENAI_MODEL,
    MAX_TOKENS
)


def _create_prompt(context, topic=""):
    """
    Create the prompt for script generation
    
    Args:
        context: The combined text from uploaded documents
        topic: Optional topic to focus the script on
        
    Returns:
        str: Formatted prompt for the LLM
    """
    topic_text = f" about {topic}" if topic else ""
    
    return f"""You are an educational video script writer. Based on the following notes, create a teleprompter-ready script{topic_text}.

IMPORTANT: Create ONLY the spoken words - no stage directions, no visual cues, no formatting instructions.

The script should:
- Be written exactly as it should be spoken aloud
- Have a clear introduction, body, and conclusion
- Be conversational and engaging (like talking to a student)
- Be approximately 2-3 minutes when read aloud
- Break complex concepts into simple, easy-to-understand explanations
- Use natural transitions between topics
- Sound like a real teacher explaining the concept

DO NOT include:
- Visual cues like [VISUAL: ...]
- Stage directions or actions
- Formatting instructions
- Anything other than the actual spoken words

Notes:
{context}

Please create the teleprompter script now - just the words to be spoken."""


def generate_script_with_claude(context, topic=""):
    """
    Generate a video script using Anthropic's Claude API
    
    Args:
        context: The combined text from uploaded documents
        topic: Optional topic to focus the script on
        
    Returns:
        str: Generated script or error message
    """
    try:
        api_key = get_anthropic_api_key()
        if not api_key:
            return "⚠️ Please set ANTHROPIC_API_KEY environment variable"
        
        client = anthropic.Anthropic(api_key=api_key)
        prompt = _create_prompt(context, topic)
        
        message = client.messages.create(
            model=ANTHROPIC_MODEL,
            max_tokens=MAX_TOKENS,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        
        return message.content[0].text
    except Exception as e:
        return f"Error generating script with Claude: {str(e)}\n\nNote: Make sure to set your ANTHROPIC_API_KEY environment variable."


def generate_script_with_openai(context, topic=""):
    """
    Generate a video script using OpenAI's GPT API
    
    Args:
        context: The combined text from uploaded documents
        topic: Optional topic to focus the script on
        
    Returns:
        str: Generated script or error message
    """
    try:
        api_key = get_openai_api_key()
        if not api_key:
            return "⚠️ Please set OPENAI_API_KEY environment variable"
        
        client = OpenAI(api_key=api_key)
        prompt = _create_prompt(context, topic)
        
        response = client.chat.completions.create(
            model=OPENAI_MODEL,
            max_tokens=MAX_TOKENS,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        
        return response.choices[0].message.content
    except Exception as e:
        return f"Error generating script with OpenAI: {str(e)}\n\nNote: Make sure to set your OPENAI_API_KEY environment variable."


def generate_script_with_azure_openai(context, topic=""):
    """
    Generate a video script using Azure OpenAI API
    
    Args:
        context: The combined text from uploaded documents
        topic: Optional topic to focus the script on
        
    Returns:
        str: Generated script or error message
    """
    try:
        api_key = get_azure_openai_api_key()
        endpoint = get_azure_openai_endpoint()
        deployment = get_azure_openai_deployment()
        api_version = get_azure_openai_api_version()
        
        if not api_key:
            return "⚠️ Please set AZURE_OPENAI_API_KEY environment variable"
        if not endpoint:
            return "⚠️ Please set AZURE_OPENAI_ENDPOINT environment variable"
        
        client = AzureOpenAI(
            api_key=api_key,
            api_version=api_version,
            azure_endpoint=endpoint
        )
        
        prompt = _create_prompt(context, topic)
        
        response = client.chat.completions.create(
            model=deployment,  # This is the deployment name in Azure
            max_tokens=MAX_TOKENS,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        
        return response.choices[0].message.content
    except Exception as e:
        return f"Error generating script with Azure OpenAI: {str(e)}\n\nNote: Make sure to set AZURE_OPENAI_API_KEY, AZURE_OPENAI_ENDPOINT, and optionally AZURE_OPENAI_DEPLOYMENT environment variables."


def generate_script(context, topic="", provider="anthropic"):
    """
    Generate a video script using the specified LLM provider
    
    Args:
        context: The combined text from uploaded documents
        topic: Optional topic to focus the script on
        provider: LLM provider to use ("anthropic", "openai", or "azure_openai")
        
    Returns:
        str: Generated script or error message
    """
    if provider == "anthropic":
        return generate_script_with_claude(context, topic)
    elif provider == "openai":
        return generate_script_with_openai(context, topic)
    elif provider == "azure_openai":
        return generate_script_with_azure_openai(context, topic)
    else:
        return f"⚠️ Unknown provider: {provider}. Please use 'anthropic', 'openai', or 'azure_openai'."
