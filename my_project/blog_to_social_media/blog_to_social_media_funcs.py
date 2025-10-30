"""
Custom functions for blog to social media conversion.
"""
import httpx
import trafilatura
from pipelex.core.memory.working_memory import WorkingMemory
from pipelex.core.stuffs.text_content import TextContent
from pipelex.system.registries.func_registry import func_registry


async def fetch_web_content(working_memory: WorkingMemory) -> TextContent:
    """
    Fetches content from a blog post URL and extracts clean article text.

    This function uses trafilatura to extract just the main article content,
    removing ads, navigation, headers, footers, and other noise. This results
    in much faster processing and better quality output.

    Args:
        working_memory: The working memory containing the blog_post_url

    Returns:
        TextContent containing the clean article text
    """
    # Get the URL from working memory
    url_stuff = working_memory.get_stuff("blog_post_url")
    url = url_stuff.content.text

    # Fetch the HTML content
    async with httpx.AsyncClient(follow_redirects=True, timeout=30.0) as client:
        response = await client.get(url)
        response.raise_for_status()
        html_content = response.text

    # Extract clean article text using trafilatura (FAST - local processing)
    clean_text = trafilatura.extract(
        html_content,
        include_comments=False,
        include_tables=True,
        no_fallback=False,
        favor_precision=True,
        with_metadata=True
    )

    # If extraction fails, fall back to raw HTML
    if not clean_text:
        clean_text = html_content

    # Return as TextContent
    return TextContent(text=clean_text)


# Register the function
func_registry.register_function(fetch_web_content, name="fetch_web_content")

