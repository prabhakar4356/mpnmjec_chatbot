---
description: Steps to deploy the MPNMJEC AI Chatbot
---

# Deploying the Chatbot

Follow these steps to deploy your project to a production environment.

## Phase 1: Preparation
1. Ensure `requirements.txt` includes `gunicorn` and `google-genai`.
2. Check that `Procfile` and `vercel.json` are present in the root directory.
3. Verify that your `.env` file contains a valid `GEMINI_API_KEY`.

## Phase 2: Platform Selection

### Option A: Render (Best for Flask)
1. Push your code to a **private** GitHub repository.
2. Link the repository to [Render](https://render.com).
3. Set the Build Command: `pip install -r requirements.txt`.
4. Set the Start Command: `gunicorn app:app`.
5. Add `GEMINI_API_KEY` to the **Environment** variables section.

### Option B: Vercel (Best for Front-end focus)
1. Install the Vercel CLI: `npm i -g vercel`.
2. Run `vercel` in the project root.
3. Follow the prompts to sync your project.
4. Set the `GEMINI_API_KEY` in the [Vercel Dashboard](https://vercel.com/dashboard).

## Phase 3: Final Verification
1. Open the provided public URL.
2. Test the chatbot with a query like "Who is the founder?".
3. Check the logs in your hosting dashboard for any initialization errors.
