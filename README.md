# Hugging Face Spaces Deploy Tutorial

Step-by-step notes and templates for deploying simple Streamlit apps on Hugging Face Spaces.

This repo is written for beginners.

## Recommended path

Use a **Docker Space** for Streamlit.

Why:
- it is the current recommended path for Streamlit on Spaces
- it is more flexible
- the same pattern also works for FastAPI, Flask, and other web apps

## Important note

Hugging Face still has documentation for built-in Streamlit Spaces, but the
Spaces changelog says new Streamlit apps should be created with the Docker template.
So this repo teaches Docker first and keeps the built-in Streamlit path only as a legacy reference.

## What is in this repo

- `01-create-a-space.md` — how to create a new Space
- `02-deploy-streamlit-with-docker.md` — the main path to teach
- `03-legacy-built-in-streamlit.md` — optional older path
- `04-troubleshooting.md` — common errors and fixes
- `templates/docker-streamlit/` — a minimal Docker Space template
- `templates/legacy-streamlit/` — a minimal built-in Streamlit Space template

## Suggested teaching order

1. Show a tiny local Streamlit app.
2. Deploy it to Streamlit Community Cloud first.
3. Move to Hugging Face Spaces with the Docker template.
4. Mention the built-in Streamlit SDK only as legacy context.

## Local note

This repo is documentation-first. The templates are intentionally minimal and copy-paste friendly.
