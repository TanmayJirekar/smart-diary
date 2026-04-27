import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import datetime

# Must be the first Streamlit command
st.set_page_config(page_title="Smart Diary Assistant", page_icon="📓", layout="wide")

import database as db
import ai_engine as ai
import utils

# Apply standard styling
utils.apply_custom_css()

# Initialize DB
db.init_db()

# --- Sidebar ---
with st.sidebar:
    st.title("📓 Smart Diary")
    
    # API Key Input
    groq_api_key = st.text_input("Groq API Key (Optional if set in .env)", type="password")
    if groq_api_key:
        import os
        os.environ["GROQ_API_KEY"] = groq_api_key
        st.success("API Key saved for this session!")

    st.markdown("---")
    menu = st.radio("Navigation", ["✍️ Add Entry", "🗓️ View Entries", "📊 Dashboard", "🎯 Goals", "🤖 AI Companion"])
    
    st.markdown("---")
    st.caption("AI-Powered Personal Diary")

# --- Page: Add Entry ---
if menu == "✍️ Add Entry":
    st.header("How was your day?")
    st.markdown("Write down your thoughts, and the AI will analyze your mood.")
    
    with st.form("entry_form", clear_on_submit=True):
        date = st.date_input("Date", datetime.date.today())
        content = st.text_area("What's on your mind?", height=150, placeholder="Dear diary...")
        submit = st.form_submit_button("Save Entry")
        
        if submit and content:
            # Analyze mood
            mood, score = ai.analyze_mood(content)
            
            # Save to DB
            date_str = date.strftime("%Y-%m-%d")
            db.add_entry(date_str, content, mood, score)
            
            st.success("Entry saved successfully!")
            st.info(f"AI Detected Mood: {mood} (Score: {score:.2f})")

# --- Page: View Entries ---
elif menu == "🗓️ View Entries":
    st.header("Your Diary Entries")
    df = db.get_all_entries_df()
    
    if df.empty:
        st.info("No entries yet. Start writing!")
    else:
        for idx, row in df.iterrows():
            # Apply styling based on mood
            card_class = "neutral"
            if "Happy" in row['mood']: card_class = "happy"
            elif "Sad" in row['mood']: card_class = "sad"
            elif "Angry" in row['mood']: card_class = "angry"
            
            st.markdown(f"""
            <div class="entry-card {card_class}">
                <div style="display:flex; justify-content:space-between;">
                    <small style="color: #64748b; font-weight: bold;">{row['date']}</small>
                    <span style="background: rgba(0,0,0,0.05); padding: 2px 8px; border-radius: 12px; font-size: 0.8em;">{row['mood']}</span>
                </div>
                <p style="margin-top: 10px; line-height: 1.5; color: #334155;">{row['content']}</p>
            </div>
            """, unsafe_allow_html=True)
            
            if st.button("Delete", key=f"del_{row['id']}"):
                db.delete_entry(row['id'])
                st.rerun()

# --- Page: Dashboard ---
elif menu == "📊 Dashboard":
    st.header("Emotional Trend Dashboard")
    df = db.get_all_entries_df()
    
    if df.empty:
        st.warning("Not enough data to show dashboard.")
    else:
        # Convert date column to datetime
        df['date'] = pd.to_datetime(df['date'])
        df = df.sort_values(by='date')
        
        # Two columns for Layout
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.subheader("Mood Over Time")
            st.line_chart(df.set_index('date')['mood_score'], use_container_width=True)
            
            # Additional Matplotlib chart example (optional but requested)
            import matplotlib.pyplot as plt
            fig, ax = plt.subplots(figsize=(6, 3))
            mood_counts = df['mood'].value_counts()
            bars = ax.bar(mood_counts.index, mood_counts.values, color=['#10b981', '#ef4444', '#f59e0b', '#9ca3af'])
            ax.set_title('Mood Distribution')
            ax.set_ylabel('Days')
            st.pyplot(fig)
            
        with col2:
            st.subheader("Smart Insights")
            with st.spinner("Generating insights..."):
                insights = ai.generate_insights(df)
            st.info(insights)
            
            st.subheader("Weekly Summary")
            with st.spinner("Summarizing..."):
                summary = ai.get_summary(df)
            st.success(summary)

# --- Page: Goals ---
elif menu == "🎯 Goals":
    st.header("Goal Tracking")
    
    with st.form("goal_form", clear_on_submit=True):
        new_goal = st.text_input("New Goal", placeholder="e.g., Run 5km every morning")
        add = st.form_submit_button("Add Goal")
        if add and new_goal:
            db.add_goal(new_goal)
            st.rerun()
            
    st.markdown("### Your Goals")
    df_goals = db.get_all_goals_df()
    
    if df_goals.empty:
        st.info("No goals set yet.")
    else:
        for idx, row in df_goals.iterrows():
            col_text, col_status, col_btn = st.columns([3, 1, 1])
            with col_text:
                if row['status'] == 'Completed':
                    st.markdown(f"<del>{row['goal_text']}</del>", unsafe_allow_html=True)
                else:
                    st.write(row['goal_text'])
            with col_status:
                new_status = st.selectbox("Status", ["Pending", "In Progress", "Completed"], 
                                         index=["Pending", "In Progress", "Completed"].index(row['status']),
                                         key=f"status_{row['id']}")
                if new_status != row['status']:
                    db.update_goal_status(row['id'], new_status)
                    st.rerun()
            with col_btn:
                if st.button("Delete", key=f"del_g_{row['id']}"):
                    db.delete_goal(row['id'])
                    st.rerun()

# --- Page: AI Companion ---
elif menu == "🤖 AI Companion":
    st.header("Chat with your AI Companion")
    st.markdown("Ask questions about your past diary entries, habits, or feelings.")
    
    df = db.get_all_entries_df()
    
    if "messages" not in st.session_state:
        st.session_state["messages"] = [{"role": "assistant", "content": "Hi! I'm here to reflect on your diary with you. What would you like to know?"}]
        
    for msg in st.session_state["messages"]:
        st.chat_message(msg["role"]).write(msg["content"])
        
    if prompt := st.chat_input("E.g., What made me happy last week?"):
        st.chat_message("user").write(prompt)
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        with st.spinner("Thinking..."):
            response = ai.chat_companion(prompt, df)
            
        st.chat_message("assistant").write(response)
        st.session_state.messages.append({"role": "assistant", "content": response})

