# 📝 Blog to Social Media Content Repurposer

AI-powered pipeline that transforms blog posts into platform-optimized social media content in seconds.

## What It Does

**Input:** Blog post URL  
**Output:** Twitter thread + LinkedIn post + Email newsletter (all ready to copy-paste)

⚡ **Processing Time:** 10-20 seconds  
🤖 **AI Model:** GPT-4o-mini (optimized for speed and quality)  
✨ **Parallel Processing:** All three formats generated simultaneously

## Table of Contents

- [What It Does](#what-it-does)
- [Technology Stack](#technology-stack)
- [Quick Start](#quick-start)
- [Performance Metrics](#performance-metrics)
- [Troubleshooting](#troubleshooting)
- [Customization](#customization)
- [Deployment](#deployment)
- [Project Structure](#project-structure)
- [Configuration](#configuration)
- [Recent Updates](#recent-updates)

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                         USER INPUT                          │
│                      (Blog Post URL)                        │
└──────────────────────────┬──────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                    PIPELEX PIPELINE                         │
│  (my_project/blog_to_social_media/blog_to_social_media.plx) │
└─────────────────────────────────────────────────────────────┘
                           │
                           ▼
        ┌──────────────────────────────────┐
        │   1. FETCH & EXTRACT (PipeFunc)  │
        │   - HTTP request to URL          │
        │   - Trafilatura text extraction  │
        │   - Removes ads, nav, headers    │
        │   - FAST: Local processing       │
        └──────────────┬───────────────────┘
                       │
                       ▼
        ┌──────────────────────────────────┐
        │  2. STRUCTURE ARTICLE (PipeLLM)  │
        │   - Extract title & key points   │
        │   - Model: gpt-4o-mini           │
        │   - Temperature: 0.1             │
        └──────────────┬───────────────────┘
                       │
                       ▼
        ┌──────────────────────────────────┐
        │  3. GENERATE VERSIONS (Parallel) │
        │   ┌──────────────────────────┐   │
        │   │ Twitter (gpt-4o-mini)    │   │
        │   │ - 8-10 tweets + emojis   │   │
        │   │ - Temp: 0.8              │   │
        │   └──────────────────────────┘   │
        │   ┌──────────────────────────┐   │
        │   │ LinkedIn (gpt-4o-mini)   │   │
        │   │ - 1300-1500 chars        │   │
        │   │ - Temp: 0.7              │   │
        │   └──────────────────────────┘   │
        │   ┌──────────────────────────┐   │
        │   │ Email (gpt-4o-mini)      │   │
        │   │ - Subject + body         │   │
        │   │ - Temp: 0.7              │   │
        │   └──────────────────────────┘   │
        │   All run SIMULTANEOUSLY ⚡      │
        └──────────────┬───────────────────┘
                       │
                       ▼
        ┌──────────────────────────────────┐
        │  4. FORMAT OUTPUT (PipeLLM)      │
        │   - Combines all versions        │
        │   - Adds metadata                │
        │   - Returns structured JSON      │
        └──────────────┬───────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│                      JSON OUTPUT                            │
│  {                                                          │
│    twitter: {...},                                          │
│    linkedin: {...},                                         │
│    email: {...}                                             │
│  }                                                          │
└─────────────────────────────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│                    FRONTEND OPTIONS                         │
│  ┌─────────────────┐          ┌─────────────────┐          │
│  │  Web UI (HTML)  │    OR    │  Python Script  │          │
│  │  frontend/      │          │  examples/      │          │
│  └─────────────────┘          └─────────────────┘          │
└─────────────────────────────────────────────────────────────┘
```

## Technology Stack

- **Pipelex v0.14.3**: Pipeline orchestration framework
- **GPT-4o-mini**: Fast, cost-effective OpenAI model
- **Trafilatura**: High-quality text extraction library
- **httpx**: Async HTTP client for web fetching
- **Gradio**: Modern Python web UI framework
- **Async/Await**: Concurrent AI processing for speed

## Quick Start

### Prerequisites

1. **Python 3.13** (or Python 3.11+)
2. **Virtual environment** activated
3. **OpenAI API Key** (configured in `.pipelex/inference/backends.toml`)

### Setup

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1

# Install dependencies (if not already installed)
pip install -r requirements_gradio.txt
```

### Option 1: Gradio Web UI (Recommended) 🎨

```powershell
# Launch the app
python app_gradio.py

# Automatically opens at http://localhost:7860
```

**Features:**
- 🎯 Simple URL input
- 📋 One-click copy buttons for all outputs
- 🔄 Real-time processing with progress
- 💡 Pre-loaded example URLs
- 🌐 Shareable public links (set `share=True`)

### Option 2: Python Script 🐍

```powershell
# Run the example script
python examples/blog_to_social_media_example.py
```

**Use Case:** Integration into other Python applications

## Project Structure

```
Blackbox/
├── app_gradio.py                         # Gradio Web UI (Main Interface)
├── my_project/blog_to_social_media/
│   ├── blog_to_social_media.plx         # Pipeline definition
│   └── blog_to_social_media_funcs.py    # Web fetcher
├── examples/
│   └── blog_to_social_media_example.py  # Usage example
└── .pipelex/
    └── inference/backends.toml           # AI configuration
```

## Key Components

### 1. Pipeline Definition (`.plx`)
Defines the workflow using Pipelex DSL:
- Concepts (data structures)
- Pipes (processing steps)
- Flow orchestration

### 2. Custom Functions (`.py`)
Python functions registered with Pipelex:
- `fetch_web_content()`: HTTP fetching
- Registered in function registry for pipeline use

### 3. LLM Integration
AI models via BlackBox AI:
- Article extraction
- Content generation (3 parallel tasks)
- Output formatting

### 4. Optional Frontend
Two deployment options:
- **API Mode**: Flask server + HTML frontend
- **Script Mode**: Direct Python execution

## Configuration

### AI Models

**Primary Model:** GPT-4o-mini (OpenAI)
- **Structure Extraction:** Temperature 0.1
- **Twitter Generation:** Temperature 0.8 (creative)
- **LinkedIn Generation:** Temperature 0.7 (professional)
- **Email Generation:** Temperature 0.7 (conversational)
- **Final Formatting:** Temperature 0.1 (precise)

**Why GPT-4o-mini?**
- ⚡ 3-4x faster than GPT-4o
- 💰 More cost-effective
- ✅ Excellent quality for content generation
- 🔄 Handles parallel requests efficiently

### Backend Configuration

API keys are configured in `.pipelex/inference/backends.toml`:

```toml
[openai]
api_key = "your-openai-api-key"
```

## Performance Metrics

| Metric | Value |
|--------|-------|
| **Average Processing Time** | 10-20 seconds |
| **Web Fetch + Extract** | ~2 seconds (local) |
| **Structure Article** | ~3 seconds |
| **Generate 3 Formats** | ~8 seconds (parallel) |
| **Format Output** | ~2 seconds |

**Optimization Highlights:**
- ✅ Trafilatura for fast local text extraction (no LLM needed)
- ✅ Parallel generation of all three formats simultaneously
- ✅ GPT-4o-mini for optimal speed/quality balance

## Troubleshooting

### JSON Parsing Errors
**Fixed:** The app now safely handles both structured and JSON string outputs.

### Slow Processing
**Fixed:** Optimized to use GPT-4o-mini (3-4x faster than GPT-4o).

### Port Already in Use
```powershell
# Find and kill process on port 7860
netstat -ano | findstr :7860
taskkill /PID <PID> /F
```

### Module Not Found
```powershell
# Ensure virtual environment is activated
.\.venv\Scripts\Activate.ps1

# Reinstall dependencies
pip install -r requirements_gradio.txt
```

### Pipelex Validation Errors
```powershell
# Activate venv first (IMPORTANT!)
.\.venv\Scripts\Activate.ps1

# Validate the pipeline
pipelex validate my_project/blog_to_social_media/blog_to_social_media.plx
```

## Customization

### Adjust Temperature (Creativity)
Edit `blog_to_social_media.plx`:
```plx
model = { model = "gpt-4o-mini", temperature = 0.9 }  # More creative
model = { model = "gpt-4o-mini", temperature = 0.3 }  # More conservative
```

### Change Number of Tweets
Edit the Twitter generation prompt to request more or fewer tweets.

### Switch to Different Model
```plx
model = { model = "gpt-4o", temperature = 0.8 }  # More powerful
model = { model = "claude-4.5-sonnet", temperature = 0.8 }  # Anthropic
```

## Deployment

### Local Network Access
The Gradio app is already configured for network access (`server_name="0.0.0.0"`).

### Public Sharing
Edit `app_gradio.py` line 222:
```python
demo.launch(share=True)  # Creates public URL (valid 72 hours)
```

### Hugging Face Spaces
1. Create a new Space on Hugging Face
2. Upload `app_gradio.py`, `requirements_gradio.txt`, and `my_project/` folder
3. Add your OpenAI API key as a secret
4. Deploy!

## Next Steps

1. ✅ Test with example URLs
2. 🎨 Customize prompts in `.plx` file
3. ⚙️ Adjust model parameters for your use case
4. 🚀 Deploy to production (Gradio Cloud, HF Spaces, etc.)

## Example Output

**Input:** https://www.paulgraham.com/greatwork.html

**Outputs:**
- 🐦 **Twitter Thread:** 8-10 engaging tweets with emojis and hooks
- 💼 **LinkedIn Post:** 1300-1500 character professional post with strategic line breaks
- 📧 **Email Newsletter:** Catchy subject line + conversational body

All formatted and ready to copy-paste directly to each platform!

## Additional Documentation

- 📖 **Detailed Guide**: `my_project/blog_to_social_media/README.md`
- ⚡ **Quick Reference**: `HOW_TO_RUN.txt`
- 📝 **Pipelex DSL Guide**: `.cursor/rules/write_pipelex.mdc`
- 🎯 **Gradio Setup**: `RUN_GRADIO.md`

## Recent Updates

### v1.1 (Latest)
- ✅ **Performance:** Optimized to use GPT-4o-mini (3-4x faster)
- ✅ **Bug Fix:** Fixed JSON parsing errors in output handling
- ✅ **Speed:** Added Trafilatura for fast local text extraction
- ✅ **Reliability:** Improved error handling and safe parsing

### v1.0
- Initial release with GPT-4o
- Basic Gradio UI
- Parallel content generation

---

## Tech Stack

**Built with:**
- 🔮 **Pipelex v0.14.3** - AI pipeline orchestration
- 🤖 **GPT-4o-mini** - OpenAI's fast model
- 🎨 **Gradio** - Modern Python web UI
- 📝 **Trafilatura** - Content extraction
- 🐍 **Python 3.13** - Latest Python

**License:** MIT  
**Author:** AI-Powered Content Repurposer  
**Repository:** Blackbox

---

💡 **Pro Tip:** For best results, use blog posts with clear structure and substantial content (500+ words).

