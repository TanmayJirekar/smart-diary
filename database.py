import sqlite3
import pandas as pd
from datetime import datetime

DB_NAME = "diary.db"

def get_connection():
    return sqlite3.connect(DB_NAME, check_same_thread=False)

def init_db():
    conn = get_connection()
    c = conn.cursor()
    
    # Create entries table
    c.execute('''
        CREATE TABLE IF NOT EXISTS entries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            content TEXT NOT NULL,
            mood TEXT NOT NULL,
            mood_score REAL NOT NULL
        )
    ''')
    
    # Create goals table
    c.execute('''
        CREATE TABLE IF NOT EXISTS goals (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            goal_text TEXT NOT NULL,
            status TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    ''')
    
    conn.commit()
    conn.close()

# --- Entries CRUD ---

def add_entry(date, content, mood, mood_score):
    conn = get_connection()
    c = conn.cursor()
    c.execute("INSERT INTO entries (date, content, mood, mood_score) VALUES (?, ?, ?, ?)",
              (date, content, mood, mood_score))
    conn.commit()
    conn.close()

def get_all_entries_df():
    conn = get_connection()
    df = pd.read_sql_query("SELECT * FROM entries ORDER BY date DESC, id DESC", conn)
    conn.close()
    return df

def delete_entry(entry_id):
    conn = get_connection()
    c = conn.cursor()
    c.execute("DELETE FROM entries WHERE id = ?", (entry_id,))
    conn.commit()
    conn.close()

# --- Goals CRUD ---

def add_goal(goal_text):
    conn = get_connection()
    c = conn.cursor()
    date_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    c.execute("INSERT INTO goals (goal_text, status, created_at) VALUES (?, ?, ?)",
              (goal_text, "Pending", date_str))
    conn.commit()
    conn.close()

def get_all_goals_df():
    conn = get_connection()
    df = pd.read_sql_query("SELECT * FROM goals ORDER BY created_at DESC", conn)
    conn.close()
    return df

def update_goal_status(goal_id, status):
    conn = get_connection()
    c = conn.cursor()
    c.execute("UPDATE goals SET status = ? WHERE id = ?", (status, goal_id))
    conn.commit()
    conn.close()

def delete_goal(goal_id):
    conn = get_connection()
    c = conn.cursor()
    c.execute("DELETE FROM goals WHERE id = ?", (goal_id,))
    conn.commit()
    conn.close()
