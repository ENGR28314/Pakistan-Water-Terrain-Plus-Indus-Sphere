# Making this a website

The Streamlit app is the live website. Deploy it (see DEPLOY.md) and share the
`https://<your-app>.streamlit.app` address.

`website/index.html` is an optional landing page (one file, no build step).
1. Open it and set `const APP_URL = "https://<your-app>.streamlit.app";` near the bottom.
2. Host it free with GitHub Pages: repo Settings -> Pages -> Branch `main`, folder `/website`.
   Your page will be at `https://<user>.github.io/<repo>/`.
3. Custom domain: add it under Pages (landing page) and in Streamlit app settings (dashboard).
