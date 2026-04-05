# 2. Deploy Streamlit with Docker

This is the main path to teach.

## Why Docker?

- Streamlit on Spaces is now best handled through the Docker SDK.
- You control the Python version and the startup command.
- The same idea extends naturally to other app types later.

## Step-by-step

1. Create a new Space and choose `Docker` as the SDK.
2. Clone the new Space repository locally.
3. Copy the files from `templates/docker-streamlit/` into the cloned repo.
4. Replace `app.py` with your own app if needed.
5. Commit and push:

```bash
git add .
git commit -m "Add Streamlit Docker Space"
git push
```

6. Wait for the build logs to finish.
7. Open the Space URL and test the app.

## Files you need

- `README.md` with a YAML header containing `sdk: docker`
- `Dockerfile`
- `requirements.txt`
- `app.py`

## Important port note

The template exposes port `7860` and sets `app_port: 7860` in the Space README YAML.

## If the build fails

- check the Python package names in `requirements.txt`
- check the startup command in the Dockerfile
- check that Streamlit is listening on `0.0.0.0`
