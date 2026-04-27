# AI-Powered Smart Personal Diary Assistant

A smart, AI-driven journal built with Python and Streamlit. This app allows users to document their daily lives while an AI engine analyzes their mood, generates summaries, tracks emotional trends, and acts as an interactive companion based on their past entries.

## Features

- **Mood Detection**: Automatically detect sentiment (Happy 😊, Sad 😔, Angry 😡, Neutral 😐) using lightweight NLP (`TextBlob`).
- **Emotional Trends**: Visualize your mood over time with interactive charts.
- **AI Companion**: Chat with a `Groq LLM` that knows your past entries, allowing you to ask questions like "What made me happy recently?".
- **Smart Summaries & Insights**: Get auto-generated weekly/daily summaries and actionable insights into your habits and emotional triggers.
- **Goal Tracking**: Set and track personal habits.
- **Privacy-First**: Stores all diary text locally in a SQLite database.

## Prerequisites

- Python 3.9+
- A Groq API Key (You can get one for free at [console.groq.com](https://console.groq.com))

## Setup & Run Locally

1. **Clone the repository or navigate to this folder**
   ```bash
   cd smart-diary
   ```

2. **Create a virtual environment (Optional but recommended)**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Add your Groq API Key**
   You can either supply the key directly in the Streamlit Sidebar UI when running the app, or create a `.env` file in the root folder (or use Streamlit secrets) and add:
   ```
   GROQ_API_KEY=gsk_your_api_key_here
   ```

5. **Run the App**
   ```bash
   streamlit run app.py
   ```

## Deploying to Streamlit Cloud

This app is fully compatible with [Streamlit Community Cloud](https://streamlit.io/cloud).

1. Push your code to a public or private GitHub repository.
2. Log into Streamlit Cloud and click "New app".
3. Select your repository, branch, and specify `app.py` as the Main file path.
4. **Important**: Go to **Advanced Settings** before clicking Deploy and paste your `GROQ_API_KEY` into the **Secrets** section:
   ```toml
   GROQ_API_KEY = "gsk_your_api_key_here"
   ```
5. Click **Deploy!** 🚀
