# AI Teaching Assistant

A modular Streamlit application for creating educational video scripts using RAG (Retrieval-Augmented Generation) and 3D avatar generation.

## Features

- 📚 **PDF Document Upload**: Upload and process PDF notes
- 🤖 **Multi-LLM Support**: Choose between Anthropic Claude, OpenAI GPT, or Azure OpenAI for script generation
- 🎬 **Video Script Generation**: AI-powered script creation from your notes
- 👤 **3D Avatar Creator**: Upload teacher images and create avatars
- 💾 **Persistent Storage**: SQLite database for documents, scripts, and avatars

## Project Structure

```
aiteach/
├── app.py              # Main Streamlit application
├── config.py           # Configuration and environment variables
├── database.py         # Database operations (SQLite)
├── pdf_processor.py    # PDF text extraction
├── llm_service.py      # LLM integration (Anthropic, OpenAI & Azure OpenAI)
├── ui_styles.py        # Custom CSS and UI styling
├── requirements.txt    # Python dependencies
└── rag_database.db     # SQLite database (auto-created)
```

## Installation

1. **Clone or navigate to the project directory**

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up API keys** (choose one or more):
   
   **For Anthropic Claude**:
   ```bash
   # Windows PowerShell
   $env:ANTHROPIC_API_KEY="your-api-key-here"
   
   # Windows CMD
   set ANTHROPIC_API_KEY=your-api-key-here
   
   # Linux/Mac
   export ANTHROPIC_API_KEY=your-api-key-here
   ```
   
   **For OpenAI GPT**:
   ```bash
   # Windows PowerShell
   $env:OPENAI_API_KEY="your-api-key-here"
   
   # Windows CMD
   set OPENAI_API_KEY=your-api-key-here
   
   # Linux/Mac
   export OPENAI_API_KEY=your-api-key-here
   ```
   
   **For Azure OpenAI**:
   ```bash
   # Windows PowerShell
   $env:AZURE_OPENAI_API_KEY="your-azure-api-key"
   $env:AZURE_OPENAI_ENDPOINT="https://your-resource-name.openai.azure.com/"
   $env:AZURE_OPENAI_DEPLOYMENT="your-deployment-name"  # Optional, defaults to "gpt-4"
   
   # Windows CMD
   set AZURE_OPENAI_API_KEY=your-azure-api-key
   set AZURE_OPENAI_ENDPOINT=https://your-resource-name.openai.azure.com/
   set AZURE_OPENAI_DEPLOYMENT=your-deployment-name
   
   # Linux/Mac
   export AZURE_OPENAI_API_KEY=your-azure-api-key
   export AZURE_OPENAI_ENDPOINT=https://your-resource-name.openai.azure.com/
   export AZURE_OPENAI_DEPLOYMENT=your-deployment-name
   ```

## Usage

1. **Start the application**:
   ```bash
   streamlit run app.py
   ```

2. **Upload PDF Notes**:
   - Navigate to the "Notes & Script Generation" tab
   - Upload one or more PDF files containing your educational notes
   - Click "Process" to extract and store the text

3. **Generate Video Script**:
   - Select your preferred LLM provider (Anthropic, OpenAI, or Azure OpenAI)
   - Optionally specify a topic
   - Click "Generate Script" to create an AI-powered video script
   - Download the script as TXT or JSON

4. **Create 3D Avatar**:
   - Navigate to the "3D Avatar Creator" tab
   - Upload a teacher image
   - Click "Create 3D Avatar"
   - Use the avatar with video generation tools like D-ID, Synthesia, or HeyGen

## Module Documentation

### `config.py`
- Manages all configuration constants
- Handles API key retrieval from environment variables
- Defines LLM model settings and page configuration

### `database.py`
- Provides database initialization and CRUD operations
- Manages documents, scripts, and avatars in SQLite
- Includes utility functions for data management

### `pdf_processor.py`
- Extracts text from PDF files using PyPDF2
- Handles multi-page documents
- Provides error handling for corrupted files

### `llm_service.py`
- Unified interface for multiple LLM providers
- Supports Anthropic Claude and OpenAI GPT
- Consistent prompt templates and error handling

### `ui_styles.py`
- Custom CSS for gradient backgrounds and glassmorphism
- Reusable styling components
- Footer and UI templates

### `app.py`
- Main Streamlit application
- Orchestrates all modules
- Provides user interface and interaction logic

## API Keys

This application requires at least one of the following API keys:

- **Anthropic API Key**: Get it from [console.anthropic.com](https://console.anthropic.com)
- **OpenAI API Key**: Get it from [platform.openai.com](https://platform.openai.com)
- **Azure OpenAI**: Get your endpoint and API key from [Azure Portal](https://portal.azure.com)
  - You'll need: API Key, Endpoint URL, and Deployment Name
  - Find these in your Azure OpenAI resource under "Keys and Endpoint"

## Dependencies

- `streamlit` - Web application framework
- `anthropic` - Anthropic Claude API client
- `openai` - OpenAI GPT API client
- `PyPDF2` - PDF text extraction
- `Pillow` - Image processing

## License

This project is open source and available for educational purposes.

## Support

For issues or questions, please refer to the documentation or create an issue in the repository.
