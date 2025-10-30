# 🚀 Running the Gradio Content Repurposer

## Quick Start

### 1. Activate Virtual Environment

```bash
# On Windows PowerShell
.venv\Scripts\Activate.ps1

# On Windows CMD
.venv\Scripts\activate.bat

# On macOS/Linux
source .venv/bin/activate
```

### 2. Install Gradio

```bash
pip install gradio
```

### 3. Run the App

```bash
python app_gradio.py
```

### 4. Open in Browser

The app will automatically open in your browser at:
```
http://localhost:7860
```

---

## Features ✨

- **Simple Input**: Just paste a blog URL
- **Beautiful UI**: Modern Gradio interface with tabs
- **Copy Buttons**: Easy one-click copying for each output
- **Examples**: Pre-loaded example URLs to try
- **Real-time**: See results as they're generated

---

## Usage

1. Paste a blog post URL in the input field
2. Click **Repurpose ✨** or press Enter
3. Wait for AI to generate content (may take 30-60 seconds)
4. View results in separate tabs:
   - 🐦 Twitter Thread
   - 💼 LinkedIn Post
   - 📧 Email Newsletter
5. Click copy button to copy any output

---

## Options

### Share Publicly

To create a public link (accessible from anywhere for 72 hours):

Edit `app_gradio.py` line 164:
```python
share=True  # Change from False to True
```

Then Gradio will generate a public URL like:
```
https://xxxxxx.gradio.live
```

### Change Port

Edit `app_gradio.py` line 163:
```python
server_port=7860  # Change to your preferred port
```

---

## Troubleshooting

### "Module not found: gradio"
```bash
pip install gradio
```

### "Pipelex not initialized"
Make sure you're in the project root directory and `.pipelex` folder exists.

### "Function not found"
The pipeline functions are auto-registered on startup. Check that:
- `my_project/blog_to_social_media/blog_to_social_media_funcs.py` exists
- Virtual environment is activated

### Port already in use
Change the port in `app_gradio.py` or kill the process using port 7860:
```bash
# Windows
netstat -ano | findstr :7860
taskkill /PID <PID> /F

# macOS/Linux
lsof -ti:7860 | xargs kill -9
```

---

## Architecture

```
User Input (URL)
    ↓
Gradio Interface (app_gradio.py)
    ↓
Pipelex Pipeline (convert_blog_to_social_media)
    ↓
Custom Functions (blog_to_social_media_funcs.py)
    ↓
AI Models (via Pipelex)
    ↓
Formatted Output (Twitter/LinkedIn/Email)
```

---

## Comparison with Flask

| Feature | Gradio (app_gradio.py) | Flask (api/app.py) |
|---------|------------------------|---------------------|
| Setup | 1 file, pure Python | 2 files (API + HTML) |
| UI | Auto-generated, beautiful | Custom HTML/CSS |
| Sharing | Built-in public links | Requires deployment |
| Customization | Limited | Full control |
| Best For | Demos, prototypes | Production apps |

---

## Next Steps

- ✅ Run the app and test with different blog URLs
- 🌐 Set `share=True` to create a public demo
- 🎨 Customize the theme in `gr.themes.Soft()`
- 📊 Add analytics or logging
- 🚀 Deploy to Hugging Face Spaces (free hosting!)

---

**Enjoy your AI-powered content repurposer!** 🎉
