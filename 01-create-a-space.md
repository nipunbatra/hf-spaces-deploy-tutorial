# 1. Create a New Space

## In the browser

1. Log in to Hugging Face.
2. Click `New`.
3. Click `Space`.
4. Pick a Space name.
5. Choose visibility: public or private.
6. Choose the SDK:
   - choose `Docker` for the main tutorial
   - choose `Streamlit` only for the legacy example if that option is available
7. Create the Space.

## Important mental model

A Hugging Face Space is a **Git repository**.

That means:
- you can clone it
- you can add files locally
- you can commit
- you can push

## Typical workflow

```bash
git clone https://huggingface.co/spaces/YOUR_USERNAME/YOUR_SPACE_NAME
cd YOUR_SPACE_NAME
```

Then copy template files into the cloned repository, commit, and push.
