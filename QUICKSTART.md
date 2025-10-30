# Blog to Social Media Converter - Quick Start

## What Was Created

A complete AI workflow that:
- Fetches blog content from URLs
- Extracts main article text (removes headers, footers, ads)
- Generates 3 platform-specific versions in parallel:
  - Twitter thread (8-10 tweets with emojis and hooks)
  - LinkedIn post (1300-1500 chars, professional tone)
  - Email newsletter (subject + conversational body)
- Returns formatted JSON output ready to copy-paste

## Files Created

```
my_project/blog_to_social_media/
├── blog_to_social_media.plx        # Pipeline definition
├── blog_to_social_media_funcs.py   # Web fetching function
└── README.md                        # Documentation

examples/
└── blog_to_social_media_example.py # Usage example
```

## How to Run

```bash
# Activate venv
.venv\Scripts\Activate.ps1

# Run the example
python examples/blog_to_social_media_example.py
```

## Next Steps

1. Test the pipeline with example URLs
2. Build the frontend (see api/ folder for Flask template)
3. Deploy your content repurposing tool!

## Key Files

- Pipeline: `my_project/blog_to_social_media/blog_to_social_media.plx`
- Example: `examples/blog_to_social_media_example.py`
- API Template: See PROJECT_SUMMARY.md for Flask code

## Configuration

Your pipeline uses:
- Backend: BlackBoxAI
- Model: claude-4-sonnet
- API Key: Already configured

To change models, edit the .plx file and update the model parameter.


