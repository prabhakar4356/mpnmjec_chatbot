# 🚀 Deployment Guide: MPNMJEC AI Chatbot

This project is optimized for deployment on modern cloud platforms. Follow these steps to take your chatbot live.

## Option 1: Deploy on Render (Recommended)
Render is the easiest way to host Python/Flask applications.

1.  **Push code to GitHub**:
    *   Create a new GitHub repository.
    *   Initialize git locally: `git init`, `git add .`, `git commit -m "Initial commit"`.
    *   Push your code to GitHub.
2.  **Connect to Render**:
    *   Log in to [Render.com](https://render.com).
    *   Click **"New +"** -> **"Web Service"**.
    *   Connect your GitHub repository.
3.  **Configuration**:
    *   **Runtime**: `Python 3`
    *   **Build Command**: `pip install -r requirements.txt`
    *   **Start Command**: `gunicorn app:app`
4.  **Environment Variables**:
    *   Go to the **"Environment"** tab in Render.
    *   Add `GEMINI_API_KEY`: `[Your API Key]`
5.  **Deploy**: Click **"Create Web Service"**. Render will provide a public URL (e.g., `https://your-app.onrender.com`).

---

## Option 2: Deploy on Vercel
Vercel is excellent for projects with high-quality frontends.

1.  **Install Vercel CLI**: `npm i -g vercel`
2.  **Configuration**: Ensure you have a `vercel.json` file (one has been created for you).
3.  **Deploy**: Run `vercel` in your terminal.
4.  **Environment Variables**: Set `GEMINI_API_KEY` in the Vercel Dashboard under **Settings -> Environment Variables**.

---

## 🔒 Security Note
Never commit your `.env` file to GitHub. It is already included in your `.gitignore`. Always set your API keys using the hosting platform's dashboard.

## 🛠 Features for Production
*   **Gunicorn**: Uses a production-ready WSGI server.
*   **Static Serving**: Automatically serves your premium UI files.
*   **Scalable AI**: Uses the Gemini 2.5 Flash SDK for high-performance responses.
