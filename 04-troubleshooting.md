# 4. Troubleshooting

## Problem: the Space keeps rebuilding or fails during install

Check:
- package names in `requirements.txt`
- Python version assumptions
- missing files such as `app.py`

## Problem: Streamlit app does not open

For Docker Spaces:
- make sure the container runs `streamlit run app.py --server.address=0.0.0.0 --server.port=7860`
- make sure `app_port: 7860` is present in the README YAML

For built-in Streamlit Spaces:
- make sure the app uses port `8501`
- do not override that port in `.streamlit/config.toml`

## Problem: permission errors in Docker

Follow the Hugging Face pattern:
- create user ID `1000`
- switch to that user
- set `WORKDIR` before copying files

## Problem: app works locally but not on Spaces

Compare:
- local command vs Docker command
- local dependencies vs `requirements.txt`
- filenames and case sensitivity

## Good beginner rule

If the build fails, change only one thing at a time and rebuild.
