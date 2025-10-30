"""
Example: Convert a blog post URL to social media content (Twitter, LinkedIn, Email).

This example demonstrates how to:
1. Fetch content from a blog URL
2. Extract the main article text
3. Generate platform-specific content (Twitter thread, LinkedIn post, Email newsletter)
4. Return all formatted outputs
"""
import asyncio
import json
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Import the module to register functions
import my_project.blog_to_social_media.blog_to_social_media_funcs  # noqa: F401

from pipelex import pretty_print
from pipelex.pipelex import Pipelex
from pipelex.pipeline.execute import execute_pipeline


async def convert_blog_to_social_media(blog_url: str) -> dict:
    """
    Convert a blog post into social media content.
    
    Args:
        blog_url: The URL of the blog post to convert
        
    Returns:
        Dictionary containing Twitter thread, LinkedIn post, and Email newsletter
    """
    # Run the pipeline
    pipe_output = await execute_pipeline(
        pipe_code="convert_blog_to_social_media",
        inputs={
            "blog_post_url": blog_url,
        },
    )
    
    # Get the structured output
    # The output is already a structured Pydantic model
    result_stuff = pipe_output.main_stuff
    return {
        "twitter": result_stuff.content.twitter,
        "linkedin": result_stuff.content.linkedin,
        "email": result_stuff.content.email,
        "original_title": result_stuff.content.original_title,
        "timestamp": result_stuff.content.timestamp
    }


# Example blog URLs to try:
EXAMPLE_URLS = [
    "https://www.theverge.com/",
    "https://techcrunch.com/",
    "https://www.wired.com/story/fast-forward-what-is-generative-ai/",
]

if __name__ == "__main__":
    # Start Pipelex
    Pipelex.make()
    
    # Use the first example URL (or replace with your own)
    blog_url = EXAMPLE_URLS[0]
    
    print(f"\n🚀 Converting blog post: {blog_url}\n")
    
    # Run the conversion
    result = asyncio.run(convert_blog_to_social_media(blog_url))
    
    # Display results
    pretty_print(result, title="Social Media Content")
    
    # Show each platform's content separately
    print("\n" + "="*80)
    print("📱 TWITTER THREAD")
    print("="*80)
    pretty_print(result.get("twitter", {}))
    
    print("\n" + "="*80)
    print("💼 LINKEDIN POST")
    print("="*80)
    pretty_print(result.get("linkedin", {}))
    
    print("\n" + "="*80)
    print("📧 EMAIL NEWSLETTER")
    print("="*80)
    pretty_print(result.get("email", {}))


