# 3. Legacy Built-In Streamlit Space

This path is included only for reference.

## When to mention it

- when students want the smallest possible Hugging Face example
- when you want to explain older Streamlit Space repos

## Step-by-step

1. Create a new Space and choose `Streamlit` as the SDK.
2. Clone the repository.
3. Copy the files from `templates/legacy-streamlit/` into it.
4. Commit and push.

```bash
git add .
git commit -m "Add legacy Streamlit Space"
git push
```

## Important limitation

Built-in Streamlit Spaces only allow port `8501`.

So:
- do not override the port in `config.toml`
- keep the app simple

## Teaching note

For new projects, teach Docker Spaces first.
