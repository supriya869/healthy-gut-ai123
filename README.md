# Healthy Gut AI — SEO Article Generator (starter)

## Overview
This repo contains a starter implementation for an AI-powered SEO article generator using n8n and LLM APIs.

## Quickstart
1. Clone this repo.
2. Copy `.env.example` to `.env` and fill secrets.
3. Install Python deps: `pip install -r requirements.txt` (or just `pip install textstat`).
4. Run n8n (desktop or `npx n8n`), import workflows (see docs in n8n-workflows/).
5. Use Manual Trigger in n8n with: topic, primary_keyword, geo, content_type.

## Files
- prompts/: prompt1 and prompt2
- scripts/: validation utilities
- generated/: will contain generated articles

## Demo
Follow demo/demo_script.md to record a 5–10 minute video.

(Extend README with architecture and screenshots)
