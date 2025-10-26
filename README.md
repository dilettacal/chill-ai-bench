# AI Research Workbench

AI-powered research workbench with 5 practical tools for professionals and researchers.

## 🚀 Quick Start (Temporary Instructions)

### Prerequisites
- Python 3.12+
- OpenAI API key
- uv package manager
- Git (for pre-commit hooks)

### Setup
1. **Clone and navigate to the project:**
   ```bash
   cd chill-ai-bench
   ```

2. **Set your OpenAI API key:**
   ```bash
   export OPENAI_API_KEY='your-api-key-here'
   ```

3. **Start the FastAPI server:**
   ```bash
   cd api
   uv run uvicorn main:app --host 0.0.0.0 --port 8000 --reload
   ```

4. **Test the API:**
   ```bash
   # In another terminal
   uv run python tests/test_quickscribe.py
   ```

### 🔧 Development Setup
1. **Install pre-commit hooks:**
   ```bash
   uv run pre-commit install
   ```

2. **Run pre-commit checks:**
   ```bash
   uv run pre-commit run --all-files
   ```

3. **Pre-commit hooks will automatically:**
   - ✅ Remove unused Python imports
   - ✅ Format Python code with Black
   - ✅ Sort imports with isort
   - ✅ Lint with Ruff
   - ✅ Fix trailing whitespace
   - ✅ Ensure proper file endings

### 🌐 API Endpoints
- **Health Check:** `GET http://localhost:8000/health`
- **Generate Meeting Minutes:** `POST http://localhost:8000/api/quickscribe`
- **Stream Meeting Minutes:** `POST http://localhost:8000/api/quickscribe/stream`
- **API Documentation:** `http://localhost:8000/docs`

### 📝 QuickScribe Features
- ✅ Meeting minutes generation
- ✅ Structured markdown output
- ✅ HTML rendering
- ✅ Real-time streaming
- ✅ Professional formatting

### 🛠️ Tools (Coming Soon)
- **Phase 1:** QuickScribe ✅ (Meeting minutes)
- **Phase 2:** PaperMind (PDF summarizer)
- **Phase 3:** DeepResearch (Agentic research)
- **Phase 4:** StandupSynth (Audio synthesis)
- **Phase 5:** MailTailor (Email rewriter)

---
*Note: This is temporary setup. Full Next.js frontend coming soon!*
