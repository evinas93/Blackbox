# Blog to Social Media Converter

An AI-powered pipeline that converts blog posts into platform-specific social media content.

## 🎯 What It Does

Takes a blog post URL and generates:
1. **Twitter Thread** (8-10 tweets with hooks and emojis)
2. **LinkedIn Post** (1300-1500 characters, professional tone)
3. **Email Newsletter** (subject line + conversational body)

## 📁 Project Structure

```
my_project/blog_to_social_media/
├── blog_to_social_media.plx          # Pipeline definition
├── blog_to_social_media_funcs.py     # Custom fetch function
├── __init__.py                        # Module initialization
└── README.md                          # This file
```

## 🚀 How to Run

### Using the Example Script

```bash
python examples/blog_to_social_media_example.py
```

The example script includes sample blog URLs you can test with.

### Programmatic Usage

```python
import asyncio
import my_project.blog_to_social_media.blog_to_social_media_funcs  # Register functions

from pipelex.pipelex import Pipelex
from pipelex.pipeline.execute import execute_pipeline

# Initialize Pipelex
Pipelex.make()

# Run the pipeline
async def convert_blog(url: str):
    result = await execute_pipeline(
        pipe_code="convert_blog_to_social_media",
        inputs={"blog_post_url": url}
    )
    return result.main_stuff_as_str

# Execute
output = asyncio.run(convert_blog("https://example.com/blog-post"))
```

## 🔧 Pipeline Architecture

```
Input: Blog URL
    ↓
1. fetch_content (PipeFunc)
   - Fetches HTML from URL using HTTP request
    ↓
2. extract_article (PipeLLM)
   - Extracts main article text
   - Removes headers, footers, ads, navigation
    ↓
3. generate_all_versions (PipeParallel)
   - Generates all 3 formats concurrently:
     • generate_twitter_thread
     • generate_linkedin_post
     • generate_email_newsletter
    ↓
4. format_final_json (PipeLLM)
   - Combines all outputs into structured JSON
    ↓
Output: SocialMediaOutput
```

## 📊 Concepts Defined

### Article
- title: The article title
- main_text: Full body text (cleaned)
- key_points: Main insights/takeaways

### TwitterThread
- tweets: List of 8-10 tweet texts with emojis
- hooks: Engaging opening lines
- hashtags: Relevant hashtags

### LinkedInPost
- post_text: Formatted post with line breaks
- character_count: Total character count

### EmailNewsletter
- subject_line: Email subject
- body_text: Conversational body content

### SocialMediaOutput
- twitter: Twitter content (JSON)
- linkedin: LinkedIn content (JSON)
- email: Email content (JSON)
- original_title: Original article title
- timestamp: Processing timestamp

## 🎨 Customization

### Change LLM Model

Edit `blog_to_social_media.plx` and update the model settings:

```toml
model = { model = "gpt-4o", temperature = 0.8, max_tokens = "auto" }
```

### Adjust Prompts

Each pipe has its own `system_prompt` and `prompt` that you can customize to match your brand voice.

### Modify Output Format

Update the `SocialMediaOutput` concept structure to add/remove fields as needed.

## 🔑 Requirements

- BlackBox AI API key configured in Pipelex
- Python 3.11+
- Active internet connection for fetching blog URLs

## 🐛 Troubleshooting

### Function Not Found Error

If you see "Function 'fetch_web_content' not found in registry":

1. Ensure you import the funcs module before running:
   ```python
   import my_project.blog_to_social_media.blog_to_social_media_funcs
   ```

2. Check that the function is registered:
   ```python
   from pipelex.system.registries.func_registry import func_registry
   print(func_registry.has_function('fetch_web_content'))  # Should be True
   ```

### HTTP Errors

If blog fetching fails:
- Check the URL is accessible
- Verify the site doesn't block automated requests
- Try adding user-agent headers in `blog_to_social_media_funcs.py`

## 📝 Next Steps

1. **Test with different blogs** - Try various content types
2. **Add rate limiting** - Implement delays between requests
3. **Cache results** - Store generated content to avoid re-processing
4. **Add webhook endpoint** - Create API endpoint for the frontend
5. **Implement error handling** - Handle invalid URLs gracefully

## 💡 Tips

- Start with shorter blog posts to test faster
- Adjust temperature values for more/less creative outputs
- Use tags in the generated content for brand consistency
- Consider adding image generation for social media visuals


