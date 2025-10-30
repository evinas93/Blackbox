# 🎉 Blog to Social Media Converter - Project Complete!

## ✅ What Was Created

### 1. **Pipelex Backend Pipeline** (`my_project/blog_to_social_media/`)

A complete AI workflow that:
- ✅ Fetches blog content from URLs
- ✅ Extracts main article text (removes headers, footers, ads)
- ✅ Generates 3 platform-specific versions in parallel:
  - 📱 Twitter thread (8-10 tweets with emojis and hooks)
  - 💼 LinkedIn post (1300-1500 chars, professional tone)
  - 📧 Email newsletter (subject + conversational body)
- ✅ Returns formatted JSON output ready to copy-paste

### 2. **Files Created**

```
Blackbox/
├── my_project/
│   ├── __init__.py
│   └── blog_to_social_media/
│       ├── __init__.py
│       ├── blog_to_social_media.plx        # Pipeline definition
│       ├── blog_to_social_media_funcs.py   # Web fetching function
│       └── README.md                        # Documentation
├── examples/
│   └── blog_to_social_media_example.py     # Usage example
├── .pipelex/                                # Pipelex configuration
│   ├── inference/
│   │   └── backends.toml                   # BlackBox AI configured
│   └── ...
└── PROJECT_SUMMARY.md                       # This file
```

## 🚀 How to Use

### Quick Start

```bash
# Make sure venv is activated
.venv\Scripts\Activate.ps1

# Run the example
python examples/blog_to_social_media_example.py
```

### Custom Usage

```python
import asyncio
import my_project.blog_to_social_media.blog_to_social_media_funcs

from pipelex.pipelex import Pipelex
from pipelex.pipeline.execute import execute_pipeline

Pipelex.make()

async def convert(url):
    return await execute_pipeline(
        pipe_code="convert_blog_to_social_media",
        inputs={"blog_post_url": url}
    )

result = asyncio.run(convert("https://example.com/blog"))
print(result.main_stuff_as_str)
```

## 🎨 Next Step: Simple Frontend

### Option A: Plain HTML + JavaScript (Fastest)

Create `frontend/index.html`:

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Content Repurposer</title>
    <script src="https://cdn.tailwindcss.com"></script>
</head>
<body class="bg-gray-50">
    <div class="max-w-4xl mx-auto py-12 px-4">
        <!-- Hero -->
        <div class="text-center mb-12">
            <h1 class="text-4xl font-bold text-gray-900 mb-4">
                📱 Repurpose Content in Seconds
            </h1>
            <p class="text-xl text-gray-600">
                Transform blog posts into Twitter threads, LinkedIn posts, and email newsletters
            </p>
        </div>

        <!-- Input -->
        <div class="bg-white rounded-lg shadow-md p-6 mb-8">
            <input
                id="urlInput"
                type="url"
                placeholder="Enter blog post URL..."
                class="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            />
            <button
                id="submitBtn"
                onclick="convertBlog()"
                class="mt-4 w-full bg-blue-600 text-white py-3 rounded-lg font-semibold hover:bg-blue-700 transition"
            >
                Convert to Social Media
            </button>
        </div>

        <!-- Loading -->
        <div id="loading" class="hidden text-center py-12">
            <div class="inline-block animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600"></div>
            <p class="mt-4 text-gray-600">Converting your content...</p>
        </div>

        <!-- Results -->
        <div id="results" class="hidden space-y-6">
            <!-- Twitter -->
            <div class="bg-white rounded-lg shadow-md p-6">
                <div class="flex justify-between items-center mb-4">
                    <h3 class="text-xl font-bold text-gray-900">📱 Twitter Thread</h3>
                    <button onclick="copyToClipboard('twitter')" class="px-4 py-2 bg-blue-100 text-blue-600 rounded-lg hover:bg-blue-200">
                        Copy
                    </button>
                </div>
                <div id="twitter" class="bg-gray-50 p-4 rounded border border-gray-200 whitespace-pre-wrap"></div>
            </div>

            <!-- LinkedIn -->
            <div class="bg-white rounded-lg shadow-md p-6">
                <div class="flex justify-between items-center mb-4">
                    <h3 class="text-xl font-bold text-gray-900">💼 LinkedIn Post</h3>
                    <button onclick="copyToClipboard('linkedin')" class="px-4 py-2 bg-blue-100 text-blue-600 rounded-lg hover:bg-blue-200">
                        Copy
                    </button>
                </div>
                <div id="linkedin" class="bg-gray-50 p-4 rounded border border-gray-200 whitespace-pre-wrap"></div>
            </div>

            <!-- Email -->
            <div class="bg-white rounded-lg shadow-md p-6">
                <div class="flex justify-between items-center mb-4">
                    <h3 class="text-xl font-bold text-gray-900">📧 Email Newsletter</h3>
                    <button onclick="copyToClipboard('email')" class="px-4 py-2 bg-blue-100 text-blue-600 rounded-lg hover:bg-blue-200">
                        Copy
                    </button>
                </div>
                <div id="email" class="bg-gray-50 p-4 rounded border border-gray-200 whitespace-pre-wrap"></div>
            </div>
        </div>
    </div>

    <script>
        async function convertBlog() {
            const url = document.getElementById('urlInput').value;
            if (!url) {
                alert('Please enter a URL');
                return;
            }

            // Show loading
            document.getElementById('loading').classList.remove('hidden');
            document.getElementById('results').classList.add('hidden');

            try {
                // Call your backend API here
                const response = await fetch('YOUR_API_ENDPOINT', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ url })
                });

                const data = await response.json();

                // Display results
                document.getElementById('twitter').textContent = JSON.stringify(data.twitter, null, 2);
                document.getElementById('linkedin').textContent = data.linkedin.post_text;
                document.getElementById('email').textContent = `${data.email.subject_line}\n\n${data.email.body_text}`;

                document.getElementById('loading').classList.add('hidden');
                document.getElementById('results').classList.remove('hidden');
            } catch (error) {
                alert('Error converting content: ' + error.message);
                document.getElementById('loading').classList.add('hidden');
            }
        }

        function copyToClipboard(elementId) {
            const text = document.getElementById(elementId).textContent;
            navigator.clipboard.writeText(text);
            alert('Copied to clipboard!');
        }
    </script>
</body>
</html>
```

### Option B: Create Flask API Endpoint

Create `api/app.py`:

```python
from flask import Flask, request, jsonify
from flask_cors import CORS
import asyncio
import my_project.blog_to_social_media.blog_to_social_media_funcs

from pipelex.pipelex import Pipelex
from pipelex.pipeline.execute import execute_pipeline

app = Flask(__name__)
CORS(app)

# Initialize Pipelex
Pipelex.make()

@app.route('/convert', methods=['POST'])
def convert_blog():
    try:
        data = request.json
        url = data.get('url')
        
        if not url:
            return jsonify({'error': 'URL required'}), 400
        
        # Run pipeline
        async def run():
            result = await execute_pipeline(
                pipe_code="convert_blog_to_social_media",
                inputs={"blog_post_url": url}
            )
            return result.main_stuff_as_str
        
        output = asyncio.run(run())
        return jsonify(output)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
```

Install dependencies:
```bash
pip install flask flask-cors
```

Run the API:
```bash
python api/app.py
```

Then update the frontend to call `http://localhost:5000/convert`

## 🎯 Configuration

### BlackBox AI API
Your pipeline is configured to use:
- **Backend**: BlackBoxAI
- **Model**: claude-4-sonnet
- **API Key**: Already configured in `.pipelex/inference/backends.toml`

### Customize Models
Edit `my_project/blog_to_social_media/blog_to_social_media.plx`:
```toml
model = { model = "gpt-4o-mini", temperature = 0.7, max_tokens = "auto" }
```

Available models: `gpt-4o-mini`, `claude-4-sonnet`, `gemini-2.5-flash`, etc.

## 📊 Pipeline Flow

```
URL Input
    ↓
[fetch_content] → Fetches HTML
    ↓
[extract_article] → AI extracts main text
    ↓
[generate_all_versions] → Parallel AI generation
    ├─→ [generate_twitter_thread]
    ├─→ [generate_linkedin_post]
    └─→ [generate_email_newsletter]
    ↓
[format_final_json] → Combines outputs
    ↓
JSON Output (ready for frontend)
```

## 🚨 Important Notes

1. **Function Registration**: Always import `blog_to_social_media_funcs` before running the pipeline
2. **Virtual Environment**: Make sure `.venv` is activated
3. **API Key**: BlackBox AI key is already configured
4. **Rate Limits**: Consider adding delays for production use

## 📚 Resources

- **Pipeline File**: `my_project/blog_to_social_media/blog_to_social_media.plx`
- **Documentation**: `my_project/blog_to_social_media/README.md`
- **Example**: `examples/blog_to_social_media_example.py`
- **Pipelex Docs**: Check `.cursor/rules/` for guides

## 🎉 You're All Set!

Your AI-powered content repurposing pipeline is ready. Next steps:

1. ✅ Test with example URLs
2. ⏭️ Build the frontend (HTML above)
3. ⏭️ Create Flask API endpoint
4. ⏭️ Deploy and share!

Happy building! 🚀


