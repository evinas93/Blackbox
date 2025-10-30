"""
Gradio UI for Blog to Social Media Content Repurposer
Powered by Pipelex
"""
import gradio as gr
import asyncio
import sys
import os

# Fix Windows console encoding for emoji support
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')
    os.environ['PYTHONIOENCODING'] = 'utf-8'

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Import the function registration
import my_project.blog_to_social_media.blog_to_social_media_funcs

from pipelex.pipelex import Pipelex
from pipelex.pipeline.execute import execute_pipeline

# Initialize Pipelex
print("Initializing Pipelex...")
Pipelex.make()
print("Pipelex initialized successfully!")


def convert_blog_to_social(url: str) -> tuple:
    """
    Convert a blog post URL to social media content.

    Args:
        url: The blog post URL to convert

    Returns:
        Tuple of (twitter_thread, linkedin_post, email_newsletter)
    """
    if not url or not url.strip():
        return (
            "❌ Please enter a valid URL",
            "❌ Please enter a valid URL",
            "❌ Please enter a valid URL"
        )

    try:
        # Run the Pipelex pipeline
        async def run_pipeline():
            result = await execute_pipeline(
                pipe_code="convert_blog_to_social_media",
                inputs={"blog_post_url": url.strip()}
            )

            # Try to get structured output
            try:
                from pipelex.system.registries.stuff_registry import stuff_registry
                SocialMediaOutput = stuff_registry.get_content_class("blog_to_social_media.SocialMediaOutput")
                output = result.main_stuff_as(content_type=SocialMediaOutput)
                return output.model_dump()
            except Exception:
                # Fallback to string output
                return result.main_stuff.content.model_dump()

        # Execute the async pipeline
        output = asyncio.run(run_pipeline())

        # Parse the output - it's already a dict with structured data
        import json

        # Helper function to parse JSON strings safely
        def parse_json_field(field_value):
            if isinstance(field_value, str):
                try:
                    return json.loads(field_value)
                except json.JSONDecodeError:
                    return field_value
            return field_value

        # Extract Twitter content
        twitter_raw = output.get('twitter', '{}')
        twitter_data = parse_json_field(twitter_raw)
        if isinstance(twitter_data, dict) and 'tweets' in twitter_data:
            twitter_tweets = twitter_data['tweets']
            twitter = '\n\n'.join([f"{i+1}/ {tweet}" for i, tweet in enumerate(twitter_tweets)])
            if 'hashtags' in twitter_data and twitter_data['hashtags']:
                twitter += f"\n\n{' '.join(twitter_data['hashtags'])}"
        else:
            twitter = str(twitter_data)

        # Extract LinkedIn content
        linkedin_raw = output.get('linkedin', '{}')
        linkedin_data = parse_json_field(linkedin_raw)
        if isinstance(linkedin_data, dict) and 'post_text' in linkedin_data:
            linkedin = linkedin_data['post_text']
            char_count = linkedin_data.get('character_count', len(linkedin))
            linkedin += f"\n\n---\nCharacter count: {char_count}"
        else:
            linkedin = str(linkedin_data)

        # Extract Email content
        email_raw = output.get('email', '{}')
        email_data = parse_json_field(email_raw)
        if isinstance(email_data, dict):
            subject = email_data.get('subject_line', '')
            body = email_data.get('body_text', '')
            email = f"Subject: {subject}\n\n{body}"
        else:
            email = str(email_data)

        return (
            f"✅ Generated Twitter Thread:\n\n{twitter}",
            f"✅ Generated LinkedIn Post:\n\n{linkedin}",
            f"✅ Generated Email Newsletter:\n\n{email}"
        )

    except Exception as e:
        import traceback
        error_msg = f"❌ Error: {str(e)}\n\n{traceback.format_exc()}"
        return (error_msg, error_msg, error_msg)


# Create Gradio Interface
with gr.Blocks(
    title="Content Repurposer AI",
    theme=gr.themes.Soft(
        primary_hue="purple",
        secondary_hue="blue",
    )
) as demo:

    # Header
    gr.Markdown(
        """
        # 📝 Content Repurposer AI
        ### Turn any blog post into Twitter threads, LinkedIn posts, and newsletters in seconds

        Simply paste a blog URL below and click **Repurpose** to generate content for all platforms.
        """
    )

    # Input Section
    with gr.Row():
        url_input = gr.Textbox(
            label="Blog Post URL",
            placeholder="https://example.com/blog-post",
            lines=1,
            scale=4
        )
        submit_btn = gr.Button(
            "Repurpose ✨",
            variant="primary",
            scale=1
        )

    gr.Markdown("---")

    # Output Section
    gr.Markdown("## 📤 Generated Content")

    with gr.Tabs():
        with gr.Tab("🐦 Twitter Thread"):
            twitter_output = gr.Textbox(
                label="Twitter Thread",
                lines=15,
                show_copy_button=True,
                placeholder="Your Twitter thread will appear here..."
            )

        with gr.Tab("💼 LinkedIn Post"):
            linkedin_output = gr.Textbox(
                label="LinkedIn Post",
                lines=15,
                show_copy_button=True,
                placeholder="Your LinkedIn post will appear here..."
            )

        with gr.Tab("📧 Email Newsletter"):
            email_output = gr.Textbox(
                label="Email Newsletter",
                lines=15,
                show_copy_button=True,
                placeholder="Your email newsletter will appear here..."
            )

    # Examples
    gr.Markdown("### 💡 Try these examples:")
    gr.Examples(
        examples=[
            ["https://www.paulgraham.com/greatwork.html"],
            ["https://blog.samaltman.com/what-i-wish-someone-had-told-me"],
        ],
        inputs=url_input,
        label="Example Blog URLs"
    )

    # Footer
    gr.Markdown(
        """
        ---
        <div style="text-align: center; color: #666;">
        <p>Powered by <strong>Pipelex</strong> | AI Content Repurposing Pipeline</p>
        </div>
        """
    )

    # Connect the button to the function
    submit_btn.click(
        fn=convert_blog_to_social,
        inputs=[url_input],
        outputs=[twitter_output, linkedin_output, email_output],
        api_name="convert"
    )

    # Also allow Enter key to submit
    url_input.submit(
        fn=convert_blog_to_social,
        inputs=[url_input],
        outputs=[twitter_output, linkedin_output, email_output]
    )


# Launch the app
if __name__ == "__main__":
    print("\n" + "="*60)
    print("Starting Gradio Content Repurposer")
    print("="*60 + "\n")

    demo.launch(
        server_name="0.0.0.0",  # Makes it accessible on your network
        server_port=7860,        # Default Gradio port
        share=False,             # Set to True to create a public link
        show_error=True
    )
