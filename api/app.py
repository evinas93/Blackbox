"""
Flask API for Blog to Social Media Converter
"""
from flask import Flask, request, jsonify
from flask_cors import CORS
import asyncio
import sys
import os

# Add parent directory to path to import our modules
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Import the function registration
import my_project.blog_to_social_media.blog_to_social_media_funcs

from pipelex.pipelex import Pipelex
from pipelex.pipeline.execute import execute_pipeline

app = Flask(__name__)
CORS(app)

# Initialize Pipelex
Pipelex.make()

@app.route('/convert', methods=['POST'])
def convert_blog():
    """Convert blog post URL to social media content"""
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

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'service': 'blog-to-social-media'})

if __name__ == '__main__':
    print("Starting Flask API on http://localhost:5000")
    print("Open frontend/index.html in your browser to use the interface")
    app.run(debug=True, port=5000)

