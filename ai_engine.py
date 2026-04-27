import os
import streamlit as st
from textblob import TextBlob
from groq import Groq

# Initialize Groq client
def get_groq_client():
    # Try getting from streamit secrets first, then environment
    api_key = None
    try:
        api_key = st.secrets.get("GROQ_API_KEY", None)
    except:
        pass
        
    if not api_key:
        api_key = os.getenv("GROQ_API_KEY")
        
    if api_key:
        return Groq(api_key=api_key)
    return None

def analyze_mood(text):
    """
    Analyzes the sentiment of the text using TextBlob.
    Returns a tuple: (mood_emoji_string, polarity_score)
    """
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    
    if polarity > 0.3:
        mood = "Happy 😊"
    elif polarity < -0.3:
        mood = "Sad 😔"
    elif polarity >= -0.3 and polarity <= 0.3:
        # We can try to catch angry/stress based on certain words as polarity might be neutral/negative
        angry_words = ["angry", "mad", "furious", "hate", "frustrated", "stressed", "annoyed"]
        if any(word in text.lower() for word in angry_words):
            mood = "Angry 😡"
        else:
            mood = "Neutral 😐"
            
    return mood, polarity

def get_summary(entries_df, timeframe="Weekly"):
    """
    Uses Groq to summarize a list of entries.
    """
    client = get_groq_client()
    if not client:
        return "⚠️ Groq API key is missing. Please provide it in the sidebar to generate summaries."
        
    if entries_df.empty:
        return "No entries found to summarize."

    # Format the context
    context = ""
    for _, row in entries_df.iterrows():
        context += f"Date: {row['date']}, Mood: {row['mood']}\nContent: {row['content']}\n\n"

    prompt = f"You are a helpful and empathetic diary assistant. Please provide a brief, uplifting {timeframe.lower()} summary of the following diary entries. Focus on the main events and the emotional journey.\n\nEntries:\n{context}"

    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": "You are a smart, empathetic persona analyzing a user's private diary."
                },
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
            model="llama-3.1-8b-instant",
        )
        return chat_completion.choices[0].message.content
    except Exception as e:
        return f"Error connecting to Groq API: {str(e)}"

def generate_insights(entries_df):
    """
    Uses Groq to generate insights based on past entries to help the user improve their life.
    """
    client = get_groq_client()
    if not client:
        return "⚠️ Groq API key is missing. Please provide it in the sidebar to view insights."
        
    if len(entries_df) < 3:
        return "Not enough entries yet to generate meaningful insights. Keep journaling!"

    # Format the context
    context = ""
    for _, row in entries_df.iterrows():
        context += f"Date: {row['date']}, Mood: {row['mood']}, Text: {row['content'][:150]}...\n"

    prompt = f"Analyze the following diary entries and extract 2-3 meaningful, actionable insights regarding my habits, mood triggers, or emotional trends. Keep them brief, formatted as bullet points, and encouraging.\n\nEntries:\n{context}"

    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": "You provide emotional insights based on user's diaries to help improve their mental wellbeing."
                },
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
            model="llama-3.1-8b-instant",
        )
        return chat_completion.choices[0].message.content
    except Exception as e:
        return f"Error generating insights: {str(e)}"

def chat_companion(prompt, entries_df):
    """
    Conversational AI that answers questions using the diary entries as context.
    """
    client = get_groq_client()
    if not client:
        return "⚠️ Please set your Groq API key to start chatting!"

    # Create a compressed context to save tokens
    context = ""
    if not entries_df.empty:
        for _, row in entries_df.head(20).iterrows(): # take the last 20 entries
            context += f"[{row['date']} | Mood: {row['mood']}] {row['content']}\n"
    else:
        context = "No previous diary entries available."

    sys_prompt = (
        "You are an empathetic, helpful AI companion within a personal diary app. "
        "You have access to the user's recent diary entries. Answer their questions "
        "based ONLY on this context. If they ask something unrelated to their diary, "
        "politely guide them back or answer thoughtfully. Keep responses concise and supportive.\n\n"
        f"Context (User's Diary):\n{context}"
    )

    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {"role": "system", "content": sys_prompt},
                {"role": "user", "content": prompt}
            ],
            model="llama-3.1-8b-instant",
        )
        return chat_completion.choices[0].message.content
    except Exception as e:
        return f"Error: {str(e)}"
