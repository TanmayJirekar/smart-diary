import streamlit as st

def apply_custom_css():
    """
    Applies custom UI styling for a modern, clean, card-based interface.
    """
    st.markdown(
        """
        <style>
        /* Main background */
        .stApp {
            background-color: #f7f9fc;
        }
        
        /* Sidebar personalization */
        [data-testid="stSidebar"] {
            background-color: #ffffff;
            box-shadow: 2px 0 5px rgba(0,0,0,0.05);
        }
        
        /* Modern Card styling */
        .metric-card, .entry-card {
            background-color: white;
            border-radius: 12px;
            padding: 20px;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
            margin-bottom: 20px;
            border-left: 5px solid #4f46e5;
        }
        
        .entry-card.sad { border-left-color: #ef4444; }
        .entry-card.happy { border-left-color: #10b981; }
        .entry-card.angry { border-left-color: #f59e0b; }
        .entry-card.neutral { border-left-color: #9ca3af; }

        h1, h2, h3 {
            color: #1e293b;
            font-family: 'Inter', sans-serif;
        }
        
        /* Button styling */
        .stButton>button {
            border-radius: 8px;
            font-weight: 500;
            background-color: #4f46e5;
            color: white;
            border: none;
            padding: 0.5rem 1rem;
            transition: all 0.3s ease;
        }
        .stButton>button:hover {
            background-color: #4338ca;
            box-shadow: 0 4px 12px rgba(79, 70, 229, 0.3);
        }
        
        /* Input fields */
        .stTextInput>div>div>input, .stTextArea>div>div>textarea {
            border-radius: 8px;
            border: 1px solid #e2e8f0;
        }
        .stTextInput>div>div>input:focus, .stTextArea>div>div>textarea:focus {
            border-color: #4f46e5;
            box-shadow: 0 0 0 1px #4f46e5;
        }
        
        /* Goal items */
        .goal-item {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 12px;
            background: white;
            border-radius: 8px;
            margin-bottom: 10px;
            border: 1px solid #e2e8f0;
        }
        </style>
        """, 
        unsafe_allow_html=True
    )
