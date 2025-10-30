domain = "blog_to_social_media"
description = "Converting blog posts into platform-specific social media content"
main_pipe = "convert_blog_to_social_media"

[concept.Article]
description = """
Represents the main content extracted from a blog post, including its title, body text, and key insights.
"""

[concept.Article.structure]
title = { type = "text", description = "The title of the article", required = true }
main_text = { type = "text", description = "The full body text of the article, cleaned of headers, footers, ads, and navigation elements", required = true }
key_points = { type = "text", description = "A list of the main insights or takeaways from the article", required = true }

[concept.TwitterThread]
description = "Represents a Twitter thread optimized for engagement with multiple tweets, hooks, and hashtags."

[concept.TwitterThread.structure]
tweets = { type = "list", item_type = "text", description = "A list of 8-10 tweet texts that form the thread, including emojis", required = true }
hooks = { type = "list", item_type = "text", description = "Engaging opening lines or hooks used in the thread", required = true }
hashtags = { type = "list", item_type = "text", description = "Relevant hashtags for the thread", required = false }

[concept.LinkedInPost]
description = "Represents a professional LinkedIn post formatted with appropriate length and line breaks."

[concept.LinkedInPost.structure]
post_text = { type = "text", description = "The formatted LinkedIn post content with strategic line breaks", required = true }
character_count = { type = "integer", description = "The total number of characters in the post", required = true }

[concept.EmailNewsletter]
description = "Represents an email newsletter section with a subject line and conversational body content."

[concept.EmailNewsletter.structure]
subject_line = { type = "text", description = "The email subject line", required = true }
body_text = { type = "text", description = "The conversational body content of the email newsletter section", required = true }

[concept.SocialMediaOutput]
description = """
Represents the final combined output containing all three platform-specific content versions and metadata.
"""

[concept.SocialMediaOutput.structure]
twitter = { type = "text", description = "The Twitter thread content formatted as JSON", required = true }
linkedin = { type = "text", description = "The LinkedIn post content formatted as JSON", required = true }
email = { type = "text", description = "The email newsletter content formatted as JSON", required = true }
original_title = { type = "text", description = "The title of the original article", required = true }
timestamp = { type = "text", description = "Processing timestamp in ISO format", required = true }

[pipe.convert_blog_to_social_media]
type = "PipeSequence"
description = """
Main orchestrator that converts a blog post URL into three platform-specific content versions (Twitter thread, LinkedIn post, Email newsletter) formatted as JSON and ready for copy-paste
"""
inputs = { blog_post_url = "Text" }
output = "SocialMediaOutput"
steps = [
    { pipe = "fetch_and_extract", result = "article_text" },
    { pipe = "structure_article", result = "article" },
    { pipe = "generate_all_versions", result = "all_versions" },
    { pipe = "format_final_json", result = "final_output" },
]

[pipe.fetch_and_extract]
type = "PipeFunc"
description = "Fetches blog content and extracts clean article text using trafilatura (fast local processing)"
inputs = { blog_post_url = "Text" }
output = "Text"
function_name = "fetch_web_content"

[pipe.structure_article]
type = "PipeLLM"
description = "Structures the clean article text into title and key points"
inputs = { article_text = "Text" }
output = "Article"
model = { model = "gpt-4o-mini", temperature = 0.1, max_tokens = "auto" }
system_prompt = """
You are an expert at analyzing articles. Extract the title and key points from the provided clean article text.
"""
prompt = """
Analyze this article and extract:
1. The article title
2. The main body text
3. The key takeaways (3-5 bullet points)

@article_text
"""

[pipe.generate_all_versions]
type = "PipeParallel"
description = "Generates all three platform-specific content versions concurrently from the extracted article"
inputs = { article = "Article" }
output = "Text"
parallels = [
    { pipe = "generate_twitter_thread", result = "twitter_thread" },
    { pipe = "generate_linkedin_post", result = "linkedin_post" },
    { pipe = "generate_email_newsletter", result = "email_newsletter" },
]
add_each_output = true

[pipe.generate_twitter_thread]
type = "PipeLLM"
description = """
Creates an engaging Twitter thread with 8-10 tweets, including hooks and emojis optimized for engagement, capturing key insights from the original article
"""
inputs = { article = "Article" }
output = "TwitterThread"
model = { model = "gpt-4o-mini", temperature = 0.8, max_tokens = "auto" }
system_prompt = """
You are an expert social media content creator specializing in Twitter engagement. Your task is to generate a structured TwitterThread object that transforms article content into viral-worthy Twitter threads with compelling hooks, strategic emoji use, and maximum engagement potential.
"""
prompt = """
Transform the following article into an engaging Twitter thread optimized for maximum engagement.

@article

Create a Twitter thread with 8-10 tweets that:
- Captures the key insights and main points from the article
- Uses compelling hooks to grab attention
- Incorporates relevant emojis naturally throughout
- Maintains a conversational and engaging tone
- Ensures each tweet works both standalone and as part of the thread
- Keeps tweets within Twitter's character limits
"""

[pipe.generate_linkedin_post]
type = "PipeLLM"
description = """
Creates a professional LinkedIn post of 1300-1500 characters with strategic line breaks, following platform best practices and capturing key insights
"""
inputs = { article = "Article" }
output = "LinkedInPost"
model = { model = "gpt-4o-mini", temperature = 0.7, max_tokens = "auto" }
system_prompt = """
You are an expert LinkedIn content creator who specializes in crafting professional, engaging posts that perform well on the platform. You understand LinkedIn best practices including optimal post length (1300-1500 characters), strategic use of line breaks for readability, professional yet conversational tone, and how to capture attention while delivering value. You will generate a structured LinkedInPost object.
"""
prompt = """
Create a professional LinkedIn post based on the following article.

@article

The post should:
- Be between 1300-1500 characters
- Use strategic line breaks to enhance readability and engagement
- Follow LinkedIn best practices (professional yet conversational tone, value-driven content)
- Capture the key insights from the article
- Include a strong hook to grab attention
- Be formatted for optimal LinkedIn performance
"""

[pipe.generate_email_newsletter]
type = "PipeLLM"
description = """
Creates a conversational email newsletter section with an engaging subject line, ready for copy-paste
"""
inputs = { article = "Article" }
output = "EmailNewsletter"
model = { model = "gpt-4o-mini", temperature = 0.7, max_tokens = "auto" }
system_prompt = """
You are an expert email newsletter writer who creates engaging, conversational content that resonates with readers. Your task is to generate a structured EmailNewsletter object based on the provided article.
"""
prompt = """
Transform the following article into a conversational email newsletter section.

@article

Create an engaging subject line that captures attention and makes people want to open the email. Then write a conversational body that presents the key insights from the article in a friendly, approachable tone. Use short paragraphs, personal language, and maintain reader engagement throughout.
"""

[pipe.format_final_json]
type = "PipeLLM"
description = """
Combines all three platform-specific outputs into a single formatted JSON structure with metadata, ready for copy-paste
"""
inputs = { article = "Article", twitter_thread = "TwitterThread", linkedin_post = "LinkedInPost", email_newsletter = "EmailNewsletter" }
output = "SocialMediaOutput"
model = { model = "gpt-4o-mini", temperature = 0.1, max_tokens = "auto" }
system_prompt = """
You are a data formatting assistant. Your task is to combine multiple platform-specific content outputs into a single structured SocialMediaOutput object with proper metadata.
"""
prompt = """
Combine the following content pieces into a final structured output:

@article

@twitter_thread

@linkedin_post

@email_newsletter

Create a comprehensive SocialMediaOutput that includes all the platform-specific content and relevant metadata (such as the original article title and current timestamp).
"""

