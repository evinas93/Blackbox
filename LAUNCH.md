# 🚀 Launch Guide - Content Repurposer AI

## Quick Start (Gradio UI)

### 1. Activate Virtual Environment
```powershell
.venv\Scripts\Activate.ps1
```

### 2. Launch the App
```powershell
python app_gradio.py
```

### 3. Open in Browser
The app will automatically open at: **http://localhost:7860**

## Features

✨ **Clean Tabbed Interface**
- 🐦 Twitter Thread tab
- 💼 LinkedIn Post tab  
- 📧 Email Newsletter tab

✨ **Built-in Copy Buttons**
- One-click copy for each output

✨ **Example URLs**
- Paul Graham essays
- Sam Altman blog posts

## Usage

1. **Paste URL** - Enter any blog post URL
2. **Click "Repurpose ✨"** - AI processes the content
3. **Copy & Use** - Each tab has a copy button

## Settings

- **Public Sharing:** Set `share=True` in line 213 to get a public URL
- **Port:** Default 7860, change `server_port` to use different port
- **Network Access:** Already configured for `0.0.0.0` (accessible on LAN)

## Troubleshooting

**App won't start?**
```powershell
pip install gradio
```

**Pipeline errors?**
```powershell
pipelex validate my_project/blog_to_social_media/blog_to_social_media.plx
```

**Port already in use?**
Change `server_port=7860` to another number in `app_gradio.py`

## What Happens Behind the Scenes

```
Your URL → Fetch HTML → Extract Article → Generate Content → Display Results
                         (httpx)         (Claude AI)       (Parallel)
```

1. **Fetch:** Downloads webpage HTML
2. **Extract:** AI removes ads/navigation, keeps main content
3. **Generate:** Creates 3 versions simultaneously:
   - Twitter: 8-10 engaging tweets with emojis
   - LinkedIn: Professional post (1300-1500 chars)
   - Email: Subject line + conversational body
4. **Format:** Ready-to-paste output with metadata

## Tech Stack

- **Frontend:** Gradio (Pure Python UI)
- **Pipeline:** Pipelex
- **AI:** BlackBox AI (Claude Sonnet 4)
- **HTTP:** httpx with async support

---

**Powered by Pipelex** | AI Content Repurposing Pipeline

