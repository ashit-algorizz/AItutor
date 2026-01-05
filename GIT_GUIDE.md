# Git Configuration Guide

## .gitignore Created

A comprehensive `.gitignore` file has been created to exclude unnecessary files from version control.

---

## What's Ignored (Not Tracked by Git)

### 🔒 Sensitive Files
- `.env` - Contains API keys and credentials
- `setup_azure.ps1` - Azure setup script

### 🗄️ Database Files
- `rag_database.db` - SQLite database with user data
- `*.db`, `*.sqlite`, `*.sqlite3` - All database files

### 🐍 Python Cache
- `__pycache__/` - Python bytecode cache
- `*.pyc`, `*.pyo` - Compiled Python files
- `*.egg-info/` - Package metadata

### 🧪 Testing & Development
- `test_env.py` - Environment testing script
- `.pytest_cache/` - Test cache
- `.coverage` - Coverage reports

### 💻 IDE & OS Files
- `.vscode/`, `.idea/` - IDE settings
- `.DS_Store` - macOS files
- `Thumbs.db` - Windows thumbnails

### 📦 Virtual Environment
- `venv/`, `env/` - Virtual environment folders

### 🗂️ Legacy Files
- `main.py` - Old monolithic file (kept as backup, not tracked)

---

## What's Tracked (Included in Git)

### ✅ Core Application Files
- `app.py` - Main application
- `config.py` - Configuration module
- `database.py` - Database operations
- `llm_service.py` - LLM integration
- `pdf_processor.py` - PDF processing
- `ui_styles.py` - UI styling
- `avatar_prompts.py` - Avatar prompt generator

### ✅ Configuration
- `requirements.txt` - Python dependencies
- `.gitignore` - Git ignore rules

### ✅ Documentation
- `README.md` - Main documentation
- `AZURE_SETUP.md` - Azure OpenAI setup guide
- `AVATAR_PROMPTS.md` - Avatar generation prompts
- `AVATAR_QUICK_START.md` - Avatar quick reference
- `TELEPROMPTER_SCRIPTS.md` - Script format guide

---

## Important Notes

### 🔐 Security
**NEVER commit:**
- `.env` file (contains API keys)
- Database files (may contain user data)
- Any file with credentials or secrets

### 📝 Environment Setup
When cloning the repository, users need to:

1. **Create their own `.env` file:**
   ```bash
   # Copy the example and fill in your credentials
   AZURE_OPENAI_API_KEY="your-key-here"
   AZURE_OPENAI_ENDPOINT="your-endpoint-here"
   AZURE_OPENAI_DEPLOYMENT="your-deployment-name"
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   streamlit run app.py
   ```

### 📚 Documentation Files
Documentation files (`.md` files) are currently tracked. If you want to exclude them from git, uncomment these lines in `.gitignore`:
```
# AZURE_SETUP.md
# AVATAR_PROMPTS.md
# AVATAR_QUICK_START.md
# TELEPROMPTER_SCRIPTS.md
```

---

## Git Commands Reference

### Initialize Repository
```bash
git init
git add .
git commit -m "Initial commit: AI Teaching Assistant"
```

### Check Status
```bash
git status
```

### View Ignored Files
```bash
git status --ignored
```

### Add Remote Repository
```bash
git remote add origin https://github.com/yourusername/ai-teaching-assistant.git
git push -u origin main
```

---

## Recommended .env.example File

Create a `.env.example` file (this WILL be tracked) to show users what they need:

```
# Azure OpenAI Configuration
AZURE_OPENAI_API_KEY=your-api-key-here
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_DEPLOYMENT=gpt-4o
AZURE_OPENAI_API_VERSION=2025-01-01-preview

# Optional: Anthropic API Key
# ANTHROPIC_API_KEY=your-anthropic-key-here

# Optional: OpenAI API Key
# OPENAI_API_KEY=your-openai-key-here
```

Users can copy this to `.env` and fill in their actual credentials.

---

## File Structure Summary

```
aiteach/
├── .gitignore              ✅ Tracked
├── .env                    ❌ Ignored (sensitive)
├── .env.example            ✅ Tracked (template)
├── __pycache__/            ❌ Ignored (cache)
├── rag_database.db         ❌ Ignored (user data)
├── main.py                 ❌ Ignored (legacy)
├── test_env.py             ❌ Ignored (testing)
├── setup_azure.ps1         ❌ Ignored (sensitive)
│
├── app.py                  ✅ Tracked
├── config.py               ✅ Tracked
├── database.py             ✅ Tracked
├── llm_service.py          ✅ Tracked
├── pdf_processor.py        ✅ Tracked
├── ui_styles.py            ✅ Tracked
├── avatar_prompts.py       ✅ Tracked
├── requirements.txt        ✅ Tracked
│
├── README.md               ✅ Tracked
├── AZURE_SETUP.md          ✅ Tracked
├── AVATAR_PROMPTS.md       ✅ Tracked
├── AVATAR_QUICK_START.md   ✅ Tracked
└── TELEPROMPTER_SCRIPTS.md ✅ Tracked
```

---

## Summary

✅ `.gitignore` created and configured  
✅ Sensitive files excluded (`.env`, database)  
✅ Cache and temporary files ignored  
✅ Core application files tracked  
✅ Documentation included  
✅ Ready for version control  

Your repository is now properly configured for Git!
