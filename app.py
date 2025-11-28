import streamlit as st
import openai
from openai import OpenAI
import json
import os
from datetime import datetime, timedelta
from dotenv import load_dotenv
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.style as style
from wordcloud import WordCloud
import re
from collections import Counter
import string

# Set matplotlib style for modern charts
plt.style.use('seaborn-v0_8-darkgrid' if 'seaborn-v0_8-darkgrid' in plt.style.available else 'default')

# Supabase imports
from auth import show_auth_page, check_authentication, logout, get_current_user_id, is_guest_mode
from database import get_user_stats, update_user_stats, get_user_entries, save_mood_entry, get_user_last_entries
from config import is_supabase_configured, get_supabase_client

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Student Sentiment GPT",
    page_icon="💭",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Set app-wide background gradient with modern styling
st.markdown("""
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@300;400;600;700;800&display=swap" rel="stylesheet">
<style>
    /* Import Nunito font and apply globally */
    * {
        font-family: 'Nunito', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif !important;
    }
    
    .stApp {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        background-attachment: fixed;
    }
    
    /* Remove white background from main content area */
    .main .block-container {
        background-color: transparent;
        padding: 1rem;
    }
    
    /* Typography improvements */
    h1, h2, h3, h4, h5, h6 {
        font-weight: 700 !important;
        letter-spacing: -0.5px;
        line-height: 1.2;
        color: #333333 !important;
    }
    
    h1 { font-size: 2.5rem !important; }
    h2 { font-size: 2rem !important; }
    h3 { font-size: 1.5rem !important; }
    
    p, span, div {
        line-height: 1.6;
    }
    
    /* Fix text visibility for labels and content */
    label, p, .stMarkdown, [data-testid="stWidgetLabel"], [data-testid="stMarkdownContainer"] p {
        color: #333333 !important;
    }
    
    /* Modern Card UI with Glassmorphism effect */
    [data-testid="stMetric"] {
        background: rgba(255, 255, 255, 0.95) !important;
        backdrop-filter: blur(10px);
        border-radius: 16px !important;
        padding: 20px !important;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1) !important;
        border: 1px solid rgba(255, 255, 255, 0.18);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
        margin-bottom: 1rem;
    }
    
    [data-testid="stMetric"]:hover {
        transform: translateY(-2px);
        box-shadow: 0 12px 40px rgba(0, 0, 0, 0.15) !important;
    }
    
    [data-testid="stMetric"] > div {
        padding: 0 !important;
    }
    
    [data-testid="stMetric"] label {
        font-size: 0.9rem !important;
        color: #666 !important;
        font-weight: 600 !important;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    
    [data-testid="stMetric"] [data-testid="stMetricValue"] {
        font-size: 2rem !important;
        font-weight: 800 !important;
        color: #333 !important;
    }
    
    /* Glassmorphism for custom containers */
    .glass-card {
        background: rgba(255, 255, 255, 0.95) !important;
        backdrop-filter: blur(10px);
        border-radius: 16px !important;
        padding: 24px !important;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1) !important;
        border: 1px solid rgba(255, 255, 255, 0.18);
        margin-bottom: 1.5rem;
    }
    
    /* Custom gradient progress bar */
    .custom-progress-container {
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(10px);
        border-radius: 16px;
        padding: 20px;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
        border: 1px solid rgba(255, 255, 255, 0.18);
        margin-bottom: 1rem;
    }
    
    .custom-progress-bar {
        width: 100%;
        height: 32px;
        background: rgba(0, 0, 0, 0.1);
        border-radius: 16px;
        overflow: hidden;
        box-shadow: inset 0 1px 2px rgba(0, 0, 0, 0.1);
        position: relative;
        margin: 10px 0;
    }
    
    .custom-progress-fill {
        height: 100%;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        border-radius: 16px;
        transition: width 0.5s ease;
        display: flex;
        align-items: center;
        justify-content: center;
        color: white;
        font-weight: 700;
        font-size: 0.9rem;
        text-shadow: 0 1px 2px rgba(0, 0, 0, 0.2);
    }
    
    .custom-progress-label {
        font-size: 0.85rem;
        color: #666;
        font-weight: 600;
        margin-top: 5px;
        text-align: center;
    }
    
    /* Improve spacing between dashboard rows */
    .main .block-container > div {
        margin-bottom: 2rem;
    }
    
    /* Better button styling */
    button[data-testid="baseButton-secondary"],
    button[data-testid="baseButton-primary"],
    button.stButton > button {
        border-radius: 12px !important;
        font-weight: 600 !important;
        padding: 0.75rem 1.5rem !important;
        transition: all 0.2s ease !important;
    }
    
    button[data-testid="baseButton-secondary"]:hover,
    button[data-testid="baseButton-primary"]:hover,
    button.stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15) !important;
    }
    
    /* Make secondary buttons (like Logout) have white background - must come FIRST to override other rules */
    button[data-testid="baseButton-secondary"],
    button[data-testid="stBaseButton-secondary"],
    button.kind-secondary,
    .stButton > button[data-testid="stBaseButton-secondary"],
    button[class*="etdmgzm2"] {
        background-color: #ffffff !important;
        background: #ffffff !important;
        color: #333333 !important;
        border: 1px solid rgba(0, 0, 0, 0.1) !important;
    }
    
    button[data-testid="baseButton-secondary"]:hover,
    button[data-testid="stBaseButton-secondary"]:hover,
    button.kind-secondary:hover,
    .stButton > button[data-testid="stBaseButton-secondary"]:hover,
    button[class*="etdmgzm2"]:hover {
        background-color: #f5f5f5 !important;
        background: #f5f5f5 !important;
    }
    
    /* Force dark backgrounds for primary buttons only */
    button[data-testid="baseButton-primary"]:not([data-testid="stBaseButton-secondary"]),
    button.stButton > button:not([data-testid="stBaseButton-secondary"]):not([class*="etdmgzm2"]) {
        background-color: #333333 !important;
        color: black !important;
    }
    
    textarea.stTextArea,
    textarea[aria-label],
    .stTextArea textarea {
        background-color: #ffffff !important;
        color: #333333 !important;
        caret-color: #333333 !important;
        border: 1px solid #cccccc !important;
    }
    
    /* Make placeholder text visible */
    textarea::placeholder,
    input::placeholder {
        color: #666 !important;
        opacity: 1 !important;
    }
    
    /* Make sure other form elements are readable */
    .stTextInput > div > div > input,
    input[type="text"],
    input[aria-label] {
        background-color: #ffffff !important;
        color: #333333 !important;
        caret-color: #333333 !important;
        border: 1px solid #cccccc !important;
    }
    
    .stSelectbox > div > div,
    .stSelectbox select {
        background-color: #ffffff !important;
        color: #333333 !important;
        border: 1px solid #cccccc !important;
    }
    
    .stDateInput > div > div > input {
        background-color: #ffffff !important;
        color: #333333 !important;
        border: 1px solid #cccccc !important;
        caret-color: #333333 !important;
    }
    
    /* Ensure sidebar text is readable */
    [data-testid="stSidebar"] * {
        color: black !important;
    }
    
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3,
    [data-testid="stSidebar"] h4,
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] span,
    [data-testid="stSidebar"] div {
        color: black !important;
    }
    
    /* Make sure sidebar markdown text is readable */
    [data-testid="stSidebar"] .stMarkdown {
        color: black !important;
    }
    
    [data-testid="stSidebar"] .stMarkdown * {
        color: black !important;
    }
    
    /* Style sidebar with white background */
    [data-testid="stSidebar"] {
        background-color: white;
    }
    
    /* Make sidebar content readable */
    [data-testid="stSidebar"] .block-container {
        background-color: white;
        border-radius: 10px;
        padding: 1rem;
        margin: 1rem;
    }
    
    /* Ensure tab labels are visible */
    button[data-testid="stTab"],
    [data-testid="stTab"] button {
        color: #333333 !important;
    }
    
    /* Ensure markdown text in tabs is visible */
    .stMarkdown,
    .stMarkdown p,
    .stMarkdown h1,
    .stMarkdown h2,
    .stMarkdown h3,
    .stMarkdown h4 {
        color: #333333 !important;
    }
    
    /* Add close button to sidebar header */
    [data-testid="stSidebarHeader"] {
        position: relative !important;
    }
    
    /* Hide the weird "keyboard_double_arrow_right" text in sidebar toggle button */
    /* Target the button text specifically, not the button itself */
    [data-testid="stHeader"] button[aria-label*="sidebar"] > *,
    [data-testid="stHeader"] button[aria-label*="menu"] > *,
    [data-testid="stHeader"] button:first-child > *,
    [data-testid="stHeader"] button span,
    [data-testid="stHeader"] button div,
    [data-testid="stHeader"] button p {
        font-size: 0 !important;
        line-height: 0 !important;
        opacity: 0 !important;
        visibility: hidden !important;
    }
    
    /* Style the toggle button to be clean and minimal */
    [data-testid="stHeader"] button[aria-label*="sidebar"],
    [data-testid="stHeader"] button[aria-label*="menu"],
    [data-testid="stHeader"] button:first-child {
        min-width: 30px !important;
        width: 30px !important;
        height: 30px !important;
        padding: 5px !important;
        background: transparent !important;
        border: none !important;
        position: relative !important;
    }
    
    /* Add a clean hamburger icon using CSS */
    [data-testid="stHeader"] button[aria-label*="sidebar"]::after,
    [data-testid="stHeader"] button[aria-label*="menu"]::after,
    [data-testid="stHeader"] button:first-child::after {
        content: "☰" !important;
        font-size: 18px !important;
        color: #333 !important;
        position: absolute !important;
        top: 50% !important;
        left: 50% !important;
        transform: translate(-50%, -50%) !important;
        display: block !important;
        line-height: 1 !important;
    }
    
    /* Ensure header doesn't have weird black areas */
    [data-testid="stHeader"],
    [data-testid="stHeader"] > div {
        background: transparent !important;
        border: none !important;
    }
    
    /* Fix any weird elements in header when sidebar is open */
    [data-testid="stHeader"] [class*="css"] {
        background: transparent !important;
    }
    
    /* Hide only the weird text inside the icon elements, but keep buttons functional */
    [data-testid="stIconMaterial"],
    span[data-testid="stIconMaterial"] {
        font-size: 0 !important;
        line-height: 0 !important;
        opacity: 0 !important;
        color: transparent !important;
        visibility: hidden !important;
    }
    
    /* Completely hide these header buttons */
    button[data-testid="stBaseButton-header"],
    button[data-testid="stBaseButton-headerNoPadding"],
    [data-testid="stBaseButton-header"],
    [data-testid="stBaseButton-headerNoPadding"] {
        display: none !important;
        visibility: hidden !important;
        width: 0 !important;
        height: 0 !important;
        padding: 0 !important;
        margin: 0 !important;
        opacity: 0 !important;
        position: absolute !important;
        left: -9999px !important;
    }

    /* Restore and style the sidebar close button */
    div[data-testid="stSidebarCollapseButton"] button[data-testid="stBaseButton-headerNoPadding"] {
        display: flex !important;
        visibility: visible !important;
        width: 32px !important;
        height: 32px !important;
        padding: 0 !important;
        margin: 0 !important;
        opacity: 1 !important;
        position: relative !important;
        left: auto !important;
        z-index: 1000 !important;
        
        /* Styling to match the previous look */
        background: rgba(255, 255, 255, 0.95) !important;
        border-radius: 6px !important;
        border: 1px solid rgba(0, 0, 0, 0.1) !important;
        align-items: center !important;
        justify-content: center !important;
        transition: background 0.2s !important;
    }
    
    div[data-testid="stSidebarCollapseButton"] button[data-testid="stBaseButton-headerNoPadding"]:hover {
        background: rgba(0, 0, 0, 0.1) !important;
    }

    /* Hide the default icon (chevron) inside the sidebar close button */
    div[data-testid="stSidebarCollapseButton"] button[data-testid="stBaseButton-headerNoPadding"] > * {
        display: none !important;
    }
    
    /* Add custom X icon to the sidebar close button */
    div[data-testid="stSidebarCollapseButton"] button[data-testid="stBaseButton-headerNoPadding"]::after {
        content: "✕" !important;
        font-size: 20px !important;
        color: #333 !important;
        line-height: 1 !important;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'mood_history' not in st.session_state:
    st.session_state.mood_history = []

if 'user_stats' not in st.session_state:
    st.session_state.user_stats = {
        'total_xp': 0,
        'level': 1,
        'current_streak': 0,
        'best_streak': 0,
        'badges': [],
        'last_entry_date': None,
        'total_entries': 0,
        'challenges': {},  # Phase 2: Daily challenges tracking
        'completed_challenges': [],  # Phase 2: Completed challenge IDs with dates
        'milestones': []  # Phase 2: Milestone celebrations log
    }

# File paths (kept for backward compatibility/guest mode fallback)
MOOD_HISTORY_FILE = "mood_history.json"
USER_STATS_FILE = "user_stats.json"

# Color scheme based on sentiment
SENTIMENT_COLORS = {
    "very negative": "#8B0000",  # Dark red
    "negative": "#DC143C",       # Crimson
    "neutral": "#808080",        # Gray
    "positive": "#32CD32",       # Lime green
    "very positive": "#228B22"   # Forest green
}

# Badge definitions
BADGES = {
    'first_steps': {'name': 'First Steps', 'emoji': '👣', 'description': 'Made your first entry'},
    'streak_7': {'name': 'Week Warrior', 'emoji': '🔥', 'description': '7-day streak'},
    'streak_14': {'name': 'Two Week Champion', 'emoji': '⚡', 'description': '14-day streak'},
    'streak_30': {'name': 'Monthly Master', 'emoji': '🌟', 'description': '30-day streak'},
    'streak_100': {'name': 'Century Streak', 'emoji': '💯', 'description': '100-day streak'},
    'entries_10': {'name': 'Getting Started', 'emoji': '📝', 'description': '10 total entries'},
    'entries_50': {'name': 'Self-Aware', 'emoji': '🧠', 'description': '50 total entries'},
    'entries_100': {'name': 'Mood Expert', 'emoji': '📊', 'description': '100 total entries'},
    'positive_10': {'name': 'Sunshine Seeker', 'emoji': '☀️', 'description': '10 positive entries'},
    'level_5': {'name': 'Rising Star', 'emoji': '⭐', 'description': 'Reached Level 5'},
    'level_10': {'name': 'Mood Master', 'emoji': '👑', 'description': 'Reached Level 10'},
    'level_20': {'name': 'Legend', 'emoji': '🏆', 'description': 'Reached Level 20'}
}

# Phase 2: Daily Challenge definitions
DAILY_CHALLENGES = {
    'daily_log': {
        'name': 'Daily Logger',
        'emoji': '📝',
        'description': 'Log your mood today',
        'target': 1,
        'xp_reward': 5,
        'reset_period': 'daily'
    },
    'positive_day': {
        'name': 'Positive Vibes',
        'emoji': '☀️',
        'description': 'Have a positive or very positive mood today',
        'target': 1,
        'xp_reward': 10,
        'reset_period': 'daily'
    },
    'multiple_logs': {
        'name': 'Reflection Master',
        'emoji': '🧘',
        'description': 'Log your mood 3 times today',
        'target': 3,
        'xp_reward': 15,
        'reset_period': 'daily'
    },
    'weekly_streak': {
        'name': 'Week Warrior',
        'emoji': '🔥',
        'description': 'Maintain a 5-day streak',
        'target': 5,
        'xp_reward': 25,
        'reset_period': 'weekly'
    },
    'weekly_positive': {
        'name': 'Sunshine Week',
        'emoji': '🌈',
        'description': 'Have 5 positive entries this week',
        'target': 5,
        'xp_reward': 30,
        'reset_period': 'weekly'
    }
}

# Phase 2: Milestone definitions
MILESTONES = {
    'level_5': {'name': 'Rising Star', 'emoji': '⭐', 'message': 'You\'re a Rising Star! Keep shining!'},
    'level_10': {'name': 'Mood Master', 'emoji': '👑', 'message': 'Crowned as Mood Master! You\'re amazing!'},
    'level_20': {'name': 'Legend', 'emoji': '🏆', 'message': 'You\'re a Legend! Your dedication is inspiring!'},
    'streak_7': {'name': 'Week Warrior', 'emoji': '🔥', 'message': '7 days strong! You\'re a Week Warrior!'},
    'streak_30': {'name': 'Monthly Master', 'emoji': '🌟', 'message': '30 days! You\'re a Monthly Master!'},
    'entries_50': {'name': 'Self-Aware Champion', 'emoji': '🧠', 'message': '50 entries! You\'re truly self-aware!'},
    'entries_100': {'name': 'Mood Expert', 'emoji': '📊', 'message': '100 entries! You\'re a Mood Expert!'},
}

# XP required per level (exponential growth)
def xp_for_level(level):
    """Calculate total XP needed for a level"""
    return int(100 * (level ** 1.5))

def get_level_from_xp(total_xp):
    """Calculate current level based on total XP"""
    level = 1
    while total_xp >= xp_for_level(level + 1):
        level += 1
    return level

# Warmth score color gradient (0-100)
def get_warmth_color(score):
    """Get color based on warmth score (0=cold/red, 100=warm/green)"""
    if score < 20:
        return "#8B0000"
    elif score < 40:
        return "#DC143C"
    elif score < 60:
        return "#808080"
    elif score < 80:
        return "#32CD32"
    else:
        return "#228B22"

def load_mood_history():
    """Load mood history - from Supabase if authenticated, otherwise from session/JSON"""
    user_id = get_current_user_id()
    is_guest = is_guest_mode()
    
    # If authenticated user, load from Supabase
    if user_id and not is_guest:
        try:
            supabase = st.session_state.get('supabase_client') or get_supabase_client()
            return get_user_entries(user_id, supabase)
        except Exception as e:
            st.error(f"Error loading mood history from database: {str(e)}")
            return []
    
    # Guest mode or fallback: use session state
    if 'mood_history' in st.session_state:
        return st.session_state.mood_history
    
    # Last resort: try JSON file (for migration)
    try:
        if os.path.exists(MOOD_HISTORY_FILE):
            with open(MOOD_HISTORY_FILE, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return data if isinstance(data, list) else []
    except Exception as e:
        pass
    
    return []

def save_mood_history(history):
    """Save mood history - to Supabase if authenticated, otherwise to session"""
    user_id = get_current_user_id()
    is_guest = is_guest_mode()
    
    # If authenticated user, save to Supabase
    if user_id and not is_guest:
        try:
            supabase = st.session_state.get('supabase_client') or get_supabase_client()
            # Only save the latest entry (entries are saved individually)
            # This function is mainly for backward compatibility
            return
        except Exception as e:
            st.error(f"Error saving to database: {str(e)}")
            return
    
    # Guest mode: save to session state
    st.session_state.mood_history = history

def load_user_stats():
    """Load user stats - from Supabase if authenticated, otherwise from session/JSON"""
    user_id = get_current_user_id()
    is_guest = is_guest_mode()
    
    default_stats = {
        'total_xp': 0,
        'level': 1,
        'current_streak': 0,
        'best_streak': 0,
        'badges': [],
        'last_entry_date': None,
        'total_entries': 0,
        'challenges': {},
        'completed_challenges': [],
        'milestones': []
    }
    
    # If authenticated user, load from Supabase
    if user_id and not is_guest:
        try:
            supabase = st.session_state.get('supabase_client') or get_supabase_client()
            stats = get_user_stats(user_id, supabase)
            # Parse JSON fields if they're strings
            for key in ['badges', 'challenges', 'completed_challenges', 'milestones']:
                if isinstance(stats.get(key), str):
                    try:
                        stats[key] = json.loads(stats[key])
                    except:
                        stats[key] = default_stats[key]
            return stats
        except Exception as e:
            st.error(f"Error loading user stats from database: {str(e)}")
            return default_stats
    
    # Guest mode or fallback: use session state
    if 'user_stats' in st.session_state and st.session_state.user_stats:
        return st.session_state.user_stats
    
    # Last resort: try JSON file (for migration)
    try:
        if os.path.exists(USER_STATS_FILE):
            with open(USER_STATS_FILE, 'r', encoding='utf-8') as f:
                loaded_stats = json.load(f)
                for key in ['challenges', 'completed_challenges', 'milestones']:
                    if key not in loaded_stats:
                        loaded_stats[key] = default_stats[key]
                return loaded_stats
    except Exception as e:
        pass
    
    return default_stats

def save_user_stats(stats):
    """Save user stats - to Supabase if authenticated, otherwise to session"""
    user_id = get_current_user_id()
    is_guest = is_guest_mode()
    
    # Ensure Phase 2 fields exist
    if 'challenges' not in stats:
        stats['challenges'] = {}
    if 'completed_challenges' not in stats:
        stats['completed_challenges'] = []
    if 'milestones' not in stats:
        stats['milestones'] = []
    
    # If authenticated user, save to Supabase
    if user_id and not is_guest:
        try:
            supabase = st.session_state.get('supabase_client') or get_supabase_client()
            update_user_stats(user_id, stats, supabase)
            return
        except Exception as e:
            st.error(f"Error saving to database: {str(e)}")
            return
    
    # Guest mode: save to session state
    st.session_state.user_stats = stats

def calculate_streak(history):
    """Calculate current streak based on consecutive days with entries"""
    if not history:
        return 0, 0
    
    # Sort by timestamp
    sorted_entries = sorted(history, key=lambda x: x.get('timestamp', ''), reverse=True)
    
    current_streak = 0
    best_streak = 0
    temp_streak = 0
    last_date = None
    
    # Get unique dates
    dates = set()
    for entry in sorted_entries:
        try:
            date = datetime.fromisoformat(entry.get('timestamp', '')).date()
            dates.add(date)
        except:
            continue
    
    # Sort dates descending
    sorted_dates = sorted(dates, reverse=True)
    
    if not sorted_dates:
        return 0, 0
    
    # Calculate current streak (consecutive days from today)
    today = datetime.now().date()
    expected_date = today
    
    for date in sorted_dates:
        if date == expected_date:
            current_streak += 1
            expected_date -= timedelta(days=1)
        else:
            break
    
    # Calculate best streak
    if sorted_dates:
        temp_streak = 1
        best_streak = 1
        prev_date = sorted_dates[0]
        
        for date in sorted_dates[1:]:
            if date == prev_date - timedelta(days=1):
                temp_streak += 1
                best_streak = max(best_streak, temp_streak)
            else:
                temp_streak = 1
            prev_date = date
    
    return current_streak, best_streak

def calculate_xp(entry, is_streak_bonus=False):
    """Calculate XP for an entry"""
    base_xp = 10
    warmth_bonus = entry.get('warmth_score', 50) // 10  # Up to 10 bonus XP
    streak_bonus = 5 if is_streak_bonus else 0
    
    return base_xp + warmth_bonus + streak_bonus

def check_badges(stats, history):
    """Check and award new badges"""
    new_badges = []
    current_badges = set(stats.get('badges', []))
    
    # Entry count badges
    total_entries = len(history)
    if total_entries >= 10 and 'entries_10' not in current_badges:
        new_badges.append('entries_10')
    if total_entries >= 50 and 'entries_50' not in current_badges:
        new_badges.append('entries_50')
    if total_entries >= 100 and 'entries_100' not in current_badges:
        new_badges.append('entries_100')
    
    # First entry badge
    if total_entries >= 1 and 'first_steps' not in current_badges:
        new_badges.append('first_steps')
    
    # Streak badges
    current_streak = stats.get('current_streak', 0)
    if current_streak >= 7 and 'streak_7' not in current_badges:
        new_badges.append('streak_7')
    if current_streak >= 14 and 'streak_14' not in current_badges:
        new_badges.append('streak_14')
    if current_streak >= 30 and 'streak_30' not in current_badges:
        new_badges.append('streak_30')
    if current_streak >= 100 and 'streak_100' not in current_badges:
        new_badges.append('streak_100')
    
    # Positive entry badges
    positive_count = sum(1 for e in history if e.get('sentiment') in ['positive', 'very positive'])
    if positive_count >= 10 and 'positive_10' not in current_badges:
        new_badges.append('positive_10')
    
    # Level badges
    level = stats.get('level', 1)
    if level >= 5 and 'level_5' not in current_badges:
        new_badges.append('level_5')
    if level >= 10 and 'level_10' not in current_badges:
        new_badges.append('level_10')
    if level >= 20 and 'level_20' not in current_badges:
        new_badges.append('level_20')
    
    return new_badges

def get_daily_challenges(stats, history):
    """Get available daily challenges for today"""
    today = datetime.now().date()
    today_str = today.isoformat()
    
    # Initialize challenges for today if not exists
    if 'challenges' not in stats:
        stats['challenges'] = {}
    
    challenges_status = stats.get('challenges', {})
    
    # Check if challenges need reset (daily or weekly)
    active_challenges = {}
    
    for challenge_id, challenge_def in DAILY_CHALLENGES.items():
        last_reset = challenges_status.get(challenge_id, {}).get('last_reset')
        is_completed = challenges_status.get(challenge_id, {}).get('completed', False)
        
        # Check if challenge should reset
        should_reset = False
        if not last_reset:
            should_reset = True
        else:
            try:
                last_reset_date = datetime.fromisoformat(last_reset).date()
                if challenge_def['reset_period'] == 'daily':
                    should_reset = last_reset_date < today
                elif challenge_def['reset_period'] == 'weekly':
                    # Reset on Monday (weekday 0) or after 7 days
                    days_since_reset = (today - last_reset_date).days
                    should_reset = days_since_reset >= 7 or (last_reset_date.weekday() != 0 and today.weekday() == 0)
            except:
                should_reset = True
        
        if should_reset:
            challenges_status[challenge_id] = {
                'progress': 0,
                'completed': False,
                'last_reset': today_str
            }
        
        # Calculate current progress
        current_status = challenges_status.get(challenge_id, {'progress': 0, 'completed': False})
        
        # Calculate progress based on challenge type
        progress = current_status.get('progress', 0)
        
        if challenge_id == 'daily_log':
            # Count entries today
            today_entries = [e for e in history if datetime.fromisoformat(e.get('timestamp', '')).date() == today]
            progress = len(today_entries)
        
        elif challenge_id == 'positive_day':
            # Check if any entry today is positive
            today_entries = [e for e in history if datetime.fromisoformat(e.get('timestamp', '')).date() == today]
            positive_today = any(e.get('sentiment') in ['positive', 'very positive'] for e in today_entries)
            progress = 1 if positive_today else 0
        
        elif challenge_id == 'multiple_logs':
            # Count entries today
            today_entries = [e for e in history if datetime.fromisoformat(e.get('timestamp', '')).date() == today]
            progress = len(today_entries)
        
        elif challenge_id == 'weekly_streak':
            # Check current streak
            current_streak, _ = calculate_streak(history)
            progress = min(current_streak, challenge_def['target'])
        
        elif challenge_id == 'weekly_positive':
            # Count positive entries this week
            week_start = today - timedelta(days=today.weekday())
            week_entries = [e for e in history 
                          if datetime.fromisoformat(e.get('timestamp', '')).date() >= week_start]
            positive_week = sum(1 for e in week_entries 
                              if e.get('sentiment') in ['positive', 'very positive'])
            progress = min(positive_week, challenge_def['target'])
        
        is_completed = progress >= challenge_def['target'] or current_status.get('completed', False)
        active_challenges[challenge_id] = {
            'definition': challenge_def,
            'progress': progress,
            'completed': is_completed,
            'current_status': challenges_status.get(challenge_id, {})
        }
    
    return active_challenges

def check_challenge_completion(stats, history):
    """Check and complete challenges, return newly completed challenges"""
    challenges = get_daily_challenges(stats, history)
    newly_completed = []
    
    for challenge_id, challenge_data in challenges.items():
        if challenge_data['completed'] and not challenge_data['current_status'].get('completed', False):
            # Challenge just completed
            newly_completed.append({
                'id': challenge_id,
                'definition': challenge_data['definition'],
                'xp_reward': challenge_data['definition']['xp_reward']
            })
            # Mark as completed
            if 'challenges' not in stats:
                stats['challenges'] = {}
            if challenge_id not in stats['challenges']:
                stats['challenges'][challenge_id] = {}
            stats['challenges'][challenge_id]['completed'] = True
            stats['challenges'][challenge_id]['completed_date'] = datetime.now().isoformat()
    
    return newly_completed

def check_milestones(stats, history):
    """Check for milestone achievements"""
    milestones_achieved = []
    achieved_milestones = set(stats.get('milestones', []))
    
    # Check level milestones
    level = stats.get('level', 1)
    if level >= 5 and 'level_5' not in achieved_milestones:
        milestones_achieved.append('level_5')
    if level >= 10 and 'level_10' not in achieved_milestones:
        milestones_achieved.append('level_10')
    if level >= 20 and 'level_20' not in achieved_milestones:
        milestones_achieved.append('level_20')
    
    # Check streak milestones
    current_streak = stats.get('current_streak', 0)
    if current_streak >= 7 and 'streak_7' not in achieved_milestones:
        milestones_achieved.append('streak_7')
    if current_streak >= 30 and 'streak_30' not in achieved_milestones:
        milestones_achieved.append('streak_30')
    
    # Check entry milestones
    total_entries = len(history)
    if total_entries >= 50 and 'entries_50' not in achieved_milestones:
        milestones_achieved.append('entries_50')
    if total_entries >= 100 and 'entries_100' not in achieved_milestones:
        milestones_achieved.append('entries_100')
    
    return milestones_achieved

def extract_words_from_text(text):
    """Extract meaningful words from user input text"""
    if not text:
        return []
    
    # Convert to lowercase and remove punctuation
    text = text.lower()
    text = text.translate(str.maketrans('', '', string.punctuation))
    
    # Split into words
    words = text.split()
    
    # Common stop words to filter out
    stop_words = {'i', 'am', 'is', 'are', 'was', 'were', 'be', 'been', 'being', 
                  'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would', 
                  'should', 'could', 'may', 'might', 'must', 'can', 'the', 'a', 
                  'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 
                  'with', 'by', 'from', 'as', 'it', 'this', 'that', 'these', 
                  'those', 'he', 'she', 'they', 'we', 'you', 'me', 'him', 'her', 
                  'us', 'them', 'my', 'your', 'his', 'her', 'its', 'our', 'their',
                  'what', 'which', 'who', 'when', 'where', 'why', 'how', 'about',
                  'into', 'through', 'during', 'before', 'after', 'above', 'below',
                  'up', 'down', 'out', 'off', 'over', 'under', 'again', 'further',
                  'then', 'once', 'here', 'there', 'when', 'where', 'why', 'how',
                  'all', 'each', 'few', 'more', 'most', 'other', 'some', 'such',
                  'no', 'nor', 'not', 'only', 'own', 'same', 'so', 'than', 'too',
                  'very', 's', 't', 'can', 'will', 'just', 'don', 'should', 'now'}
    
    # Filter out stop words and short words (less than 3 characters)
    meaningful_words = [w for w in words if w not in stop_words and len(w) >= 3]
    
    return meaningful_words

def get_openai_client():
    """Initialize and return OpenAI client"""
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("OPENAI_API_KEY not found in environment variables")
    return OpenAI(api_key=api_key)

def analyze_sentiment(user_text, history_context):
    """Analyze sentiment using OpenAI GPT-4o-mini"""
    try:
        client = get_openai_client()
        
        # Build context from last 10 entries
        context_prompt = ""
        if history_context:
            context_prompt = "\n\nRecent entries for context:\n"
            for entry in history_context[-10:]:
                context_prompt += f"- Sentiment: {entry.get('sentiment', 'N/A')}, "
                context_prompt += f"Keywords: {', '.join(entry.get('keywords', []))}, "
                context_prompt += f"Score: {entry.get('warmth_score', 'N/A')}\n"
        
        system_prompt = """You are a compassionate AI assistant helping students understand their emotional well-being. 
        Analyze the student's input and return a JSON object with:
        - sentiment: one of "very negative", "negative", "neutral", "positive", "very positive"
        - keywords: array of 3-8 concise keyword strings that capture the emotional essence
        - warmth_score: integer from 0-100 (0=cold/negative, 100=very warm/positive)
        - message: a brief, heart-warming, validating reply in <= 50 words (no diagnoses, just empathy and support)
        
        Use the context from recent entries to personalize your response. Return ONLY valid JSON, no additional text."""
        
        user_prompt = f"Student's input: {user_text}{context_prompt}"
        
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            response_format={"type": "json_object"},
            temperature=0.7
        )
        
        result = json.loads(response.choices[0].message.content)
        
        # Validate result structure
        required_fields = ['sentiment', 'keywords', 'warmth_score', 'message']
        for field in required_fields:
            if field not in result:
                raise ValueError(f"Missing required field: {field}")
        
        return result
        
    except ValueError as e:
        raise e
    except Exception as e:
        raise Exception(f"OpenAI API error: {str(e)}")

# Authentication check - must be first
if not check_authentication():
    show_auth_page()
    st.stop()

# Handle guest data migration if pending
if st.session_state.get('pending_migration') and st.session_state.get('authenticated'):
    try:
        from database import migrate_guest_data
        user_id = get_current_user_id()
        supabase = st.session_state.get('supabase_client') or get_supabase_client()
        
        gamification_funcs = {
            'calculate_streak': calculate_streak,
            'calculate_xp': calculate_xp,
            'get_level_from_xp': get_level_from_xp,
            'check_badges': check_badges
        }
        
        migrate_guest_data(user_id, st.session_state.get('migration_entries', []), supabase, gamification_funcs)
        st.session_state['pending_migration'] = False
        st.session_state['migration_entries'] = []
        st.success("✅ Guest data migrated successfully!")
    except Exception as e:
        st.error(f"Error migrating guest data: {str(e)}")

# Load data on startup with loading indicator
if 'data_loaded' not in st.session_state:
    with st.spinner("Loading your data..."):
        if not st.session_state.mood_history:
            st.session_state.mood_history = load_mood_history()
        
        if not st.session_state.user_stats.get('total_entries'):
            loaded_stats = load_user_stats()
            # Update stats with calculated values
            current_streak, best_streak = calculate_streak(st.session_state.mood_history)
            loaded_stats['current_streak'] = current_streak
            loaded_stats['best_streak'] = best_streak
            loaded_stats['total_entries'] = len(st.session_state.mood_history)
            st.session_state.user_stats = loaded_stats
        
        st.session_state['data_loaded'] = True

# Main UI
st.markdown("""
<div style='background: white; padding: 25px; border-radius: 15px; margin-bottom: 25px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);'>
    <h1 style='margin: 0; color: #333333; font-size: 32px;'>💭 Student Sentiment GPT</h1>
    <p style='margin: 10px 0 0 0; color: #333333; font-size: 16px;'>Analyze your emotional well-being with AI</p>
</div>
""", unsafe_allow_html=True)

# User info and logout
col_user, col_logout = st.columns([4, 1])
with col_user:
    if st.session_state.get('authenticated') and st.session_state.get('user_email'):
        st.markdown(f"""
        <p style='margin: 0 0 15px 0; color: #333333; font-size: 14px;'>👤 Logged in as: <strong>{st.session_state.user_email}</strong></p>
        """, unsafe_allow_html=True)
    elif st.session_state.get('is_guest'):
        st.markdown("""
        <p style='margin: 0 0 15px 0; color: #333333; font-size: 14px;'>👤 Guest Mode - Data will not be saved permanently</p>
        """, unsafe_allow_html=True)
with col_logout:
    if st.session_state.get('authenticated') or st.session_state.get('is_guest'):
        if st.button("🚪 Logout", use_container_width=True):
            logout()

# Add global JavaScript to create working close button in sidebar header (before sidebar content)
st.markdown("""
<script>
(function() {
    function setupCloseButton() {
        const header = document.querySelector('[data-testid="stSidebarHeader"]');
        if (header) {
            // Remove existing button if any
            const existing = header.querySelector('.sidebar-close-btn');
            if (existing) existing.remove();
            
            // Create close button
            const closeBtn = document.createElement('button');
            closeBtn.className = 'sidebar-close-btn';
            closeBtn.innerHTML = '✕';
            closeBtn.style.cssText = 'position: absolute; top: 10px; right: 10px; width: 32px; height: 32px; display: flex; align-items: center; justify-content: center; background: rgba(255, 255, 255, 0.95); border: 1px solid rgba(0, 0, 0, 0.1); border-radius: 6px; cursor: pointer; font-size: 18px; color: #333; z-index: 1001; transition: background 0.2s; padding: 0; margin: 0;';
            closeBtn.onmouseover = function() { this.style.background = 'rgba(0,0,0,0.1)'; };
            closeBtn.onmouseout = function() { this.style.background = 'rgba(255, 255, 255, 0.95)'; };
            closeBtn.onclick = function(e) {
                e.preventDefault();
                e.stopPropagation();
                const sidebar = document.querySelector('[data-testid="stSidebar"]');
                if (sidebar) {
                    // Slide sidebar out
                    sidebar.style.transform = 'translateX(-100%)';
                    sidebar.style.transition = 'transform 0.3s ease';
                    setTimeout(function() {
                        sidebar.style.display = 'none';
                    }, 300);
                }
            };
            header.style.position = 'relative';
            header.appendChild(closeBtn);
        }
    }
    
    // Run on load
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', setupCloseButton);
    } else {
        setupCloseButton();
    }
    
    // Run after delays to catch sidebar when it opens
    setTimeout(setupCloseButton, 500);
    setTimeout(setupCloseButton, 1500);
    
    // Watch for changes
    const observer = new MutationObserver(function() {
        setTimeout(setupCloseButton, 100);
    });
    observer.observe(document.body, { childList: true, subtree: true });
})();
</script>
""", unsafe_allow_html=True)

# Gamification sidebar section
with st.sidebar:
    st.markdown("""
    <div style='background: white; padding: 15px; border-radius: 10px; margin-bottom: 15px; box-shadow: 0 2px 4px rgba(0,0,0,0.1);'>
        <h2 style='margin: 0; color: #333333; font-size: 20px;'>🎮 Your Progress</h2>
    </div>
    """, unsafe_allow_html=True)
    
    stats = st.session_state.user_stats
    
    # Level and XP with custom gradient progress bar
    current_level = stats.get('level', 1)
    total_xp = stats.get('total_xp', 0)
    xp_for_next = xp_for_level(current_level + 1)
    xp_in_current = total_xp - xp_for_level(current_level) if current_level > 1 else total_xp
    xp_needed = xp_for_next - total_xp
    
    # Calculate progress (capped at 1.0 to prevent errors)
    if current_level > 1:
        xp_range = xp_for_next - xp_for_level(current_level)
        progress = min(xp_in_current / xp_range if xp_range > 0 else 0, 1.0)
    else:
        progress = min(total_xp / xp_for_next if xp_for_next > 0 else 0, 1.0)
    
    progress_percent = int(progress * 100)
    
    st.markdown(f"""
    <div class="custom-progress-container">
        <h3 style='margin: 0 0 15px 0; color: #333333; font-size: 18px; font-weight: 700;'>Level {current_level} ⭐</h3>
        <div class="custom-progress-bar">
            <div class="custom-progress-fill" style="width: {progress_percent}%;">
                {progress_percent}%
            </div>
        </div>
        <div class="custom-progress-label">
            <strong>{total_xp:,} XP</strong> / {xp_for_next:,} XP needed for Level {current_level + 1}
        </div>
        <div style="text-align: center; margin-top: 8px; color: #888; font-size: 0.85rem;">
            {xp_needed:,} XP to next level
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Streaks
    st.markdown("---")
    st.markdown("""
    <div style='background: white; padding: 12px 15px; border-radius: 8px; margin-bottom: 10px; box-shadow: 0 2px 4px rgba(0,0,0,0.1);'>
        <h3 style='margin: 0; color: #333333; font-size: 16px;'>🔥 Streaks</h3>
    </div>
    """, unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Current", f"{stats.get('current_streak', 0)} days")
    with col2:
        st.metric("Best", f"{stats.get('best_streak', 0)} days")
    
    # Badges (showing only recent 3)
    st.markdown("---")
    st.markdown("""
    <div style='background: white; padding: 12px 15px; border-radius: 8px; margin-bottom: 10px; box-shadow: 0 2px 4px rgba(0,0,0,0.1);'>
        <h3 style='margin: 0; color: #333333; font-size: 16px;'>🏆 Recent Badges</h3>
    </div>
    """, unsafe_allow_html=True)
    badges = stats.get('badges', [])
    if badges:
        for badge_id in badges[-3:]:  # Show only last 3
            badge = BADGES.get(badge_id, {})
            st.markdown(f"{badge.get('emoji', '🏅')} **{badge.get('name', badge_id)}**")
        if len(badges) > 3:
            st.caption(f"... and {len(badges) - 3} more! (See Achievement Gallery)")
    else:
        st.caption("No badges yet. Keep logging to earn badges!")
    
    # Phase 2: Daily Challenges with modern card display
    st.markdown("---")
    st.markdown("""
    <div class="glass-card" style='margin-bottom: 15px;'>
        <h3 style='margin: 0; color: #333333; font-size: 18px; font-weight: 700;'>🎯 Daily Challenges</h3>
    </div>
    """, unsafe_allow_html=True)
    challenges = get_daily_challenges(stats, st.session_state.mood_history)
    
    if challenges:
        for challenge_id, challenge_data in list(challenges.items())[:3]:  # Show first 3
            def_challenge = challenge_data['definition']
            progress = challenge_data['progress']
            target = def_challenge['target']
            completed = challenge_data['completed']
            
            progress_pct = min(progress / target, 1.0) if target > 0 else 0
            progress_percent = int(progress_pct * 100)
            
            if completed:
                st.markdown(f"""
                <div class="glass-card" style='background: linear-gradient(135deg, rgba(76, 175, 80, 0.1) 0%, rgba(76, 175, 80, 0.05) 100%) !important; border: 2px solid rgba(76, 175, 80, 0.3) !important;'>
                    <div style='display: flex; align-items: center; gap: 10px; margin-bottom: 10px;'>
                        <span style='font-size: 24px;'>{def_challenge['emoji']}</span>
                        <h4 style='margin: 0; color: #333; font-weight: 700;'>{def_challenge['name']}</h4>
                        <span style='margin-left: auto; color: #4CAF50; font-weight: 700;'>✅ COMPLETE</span>
                    </div>
                    <p style='margin: 0; color: #666; font-size: 0.9rem;'>{def_challenge['description']}</p>
                    <div style='margin-top: 10px; color: #4CAF50; font-weight: 600;'>+{def_challenge['xp_reward']} XP Earned!</div>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="glass-card">
                    <div style='display: flex; align-items: center; gap: 10px; margin-bottom: 10px;'>
                        <span style='font-size: 24px;'>{def_challenge['emoji']}</span>
                        <h4 style='margin: 0; color: #333; font-weight: 700;'>{def_challenge['name']}</h4>
                    </div>
                    <p style='margin: 0 0 10px 0; color: #666; font-size: 0.9rem;'>{def_challenge['description']}</p>
                    <div class="custom-progress-bar" style='margin: 10px 0;'>
                        <div class="custom-progress-fill" style="width: {progress_percent}%; background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);">
                            {progress_percent}%
                        </div>
                    </div>
                    <div style='display: flex; justify-content: space-between; margin-top: 5px; font-size: 0.85rem; color: #888;'>
                        <span><strong>{progress}/{target}</strong> completed</span>
                        <span>Reward: <strong style='color: #667eea;'>{def_challenge['xp_reward']} XP</strong></span>
                    </div>
                </div>
                """, unsafe_allow_html=True)
    else:
        st.caption("No active challenges")
    
    st.markdown("---")
    st.markdown("""
    <div style='background: white; padding: 12px 15px; border-radius: 8px; margin-bottom: 10px; box-shadow: 0 2px 4px rgba(0,0,0,0.1);'>
        <h2 style='margin: 0; color: #333333; font-size: 18px;'>📊 Mood Evolution</h2>
    </div>
    """, unsafe_allow_html=True)
    
    if st.session_state.mood_history:
        # Time range selector
        df = pd.DataFrame(st.session_state.mood_history)
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        
        if len(df) > 0:
            min_date = df['timestamp'].min().date()
            max_date = df['timestamp'].max().date()
            
            date_range = st.date_input(
                "Select Date Range",
                value=(min_date, max_date),
                min_value=min_date,
                max_value=max_date
            )
            
            if isinstance(date_range, tuple) and len(date_range) == 2:
                start_date, end_date = date_range
                filtered_df = df[(df['timestamp'].dt.date >= start_date) & 
                                (df['timestamp'].dt.date <= end_date)]
            else:
                filtered_df = df
            
            if len(filtered_df) > 0:
                fig, ax = plt.subplots(figsize=(10, 5), facecolor='white')
                # Modern gradient line chart
                ax.plot(filtered_df['timestamp'], filtered_df['warmth_score'], 
                       marker='o', linewidth=3, markersize=8, color='#667eea', 
                       markerfacecolor='white', markeredgewidth=2, markeredgecolor='#667eea',
                       zorder=3)
                # Soft gradient fill
                ax.fill_between(filtered_df['timestamp'], filtered_df['warmth_score'], 
                               alpha=0.2, color='#667eea', zorder=1)
                # Clean styling
                ax.set_facecolor('white')
                ax.spines['top'].set_visible(False)
                ax.spines['right'].set_visible(False)
                ax.spines['left'].set_color('#e0e0e0')
                ax.spines['bottom'].set_color('#e0e0e0')
                ax.set_xlabel('Date', fontsize=11, fontweight=600, color='#666')
                ax.set_ylabel('Warmth Score', fontsize=11, fontweight=600, color='#666')
                ax.set_title('Mood Evolution Over Time', fontsize=14, fontweight=700, color='#333', pad=15)
                # Remove grid for cleaner look
                ax.grid(False)
                # Add subtle horizontal lines
                ax.axhline(y=50, color='#e0e0e0', linestyle='--', linewidth=1, alpha=0.5, zorder=0)
                plt.xticks(rotation=45, ha='right')
                plt.tight_layout()
                st.pyplot(fig, use_container_width=True)
                plt.close()
                
                # Average warmth score
                avg_score = filtered_df['warmth_score'].mean()
                st.metric("Average Warmth Score", f"{avg_score:.1f}")
    else:
        st.info("No mood data yet. Start analyzing your feelings!")

# Main content area
st.markdown("""
<div style='background: white; padding: 15px; border-radius: 10px; margin-bottom: 15px; box-shadow: 0 2px 4px rgba(0,0,0,0.1);'>
    <h3 style='margin: 0; color: #333333; font-size: 18px;'>How are you feeling today?</h3>
</div>
""", unsafe_allow_html=True)
user_input = st.text_area(
    "Share your thoughts...",
    height=150,
    placeholder="Tell me about your day, how you're feeling, what's on your mind...",
    help="Type anything you want to analyze - your feelings, thoughts, or experiences.",
    label_visibility="collapsed"
)

analyze_button = st.button("🔍 Analyze Sentiment", type="primary", use_container_width=True)

# Analyze sentiment
if analyze_button:
    if not user_input.strip():
        st.warning("Please enter some text to analyze.")
    else:
        with st.spinner("Analyzing your feelings..."):
            try:
                # Get context from last 10 entries
                user_id = get_current_user_id()
                is_guest = is_guest_mode()
                
                # Get context - from Supabase if authenticated, otherwise from session
                if user_id and not is_guest:
                    try:
                        supabase = st.session_state.get('supabase_client') or get_supabase_client()
                        context = get_user_last_entries(user_id, supabase, limit=10)
                    except:
                        context = st.session_state.mood_history[-10:] if st.session_state.mood_history else []
                else:
                    context = st.session_state.mood_history[-10:] if st.session_state.mood_history else []
                
                # Analyze sentiment
                result = analyze_sentiment(user_input, context)
                
                # Add timestamp
                result['timestamp'] = datetime.now().isoformat()
                result['user_text'] = user_input
                
                # Calculate gamification updates
                stats = st.session_state.user_stats.copy()
                
                # Check if this is a streak continuation
                today = datetime.now().date()
                last_entry_date = None
                if stats.get('last_entry_date'):
                    try:
                        last_entry_date = datetime.fromisoformat(stats['last_entry_date']).date()
                    except:
                        pass
                
                is_streak_bonus = False
                if last_entry_date:
                    if today == last_entry_date:
                        # Same day, no streak change
                        pass
                    elif today == last_entry_date + timedelta(days=1):
                        # Consecutive day
                        is_streak_bonus = True
                        stats['current_streak'] = stats.get('current_streak', 0) + 1
                    else:
                        # Streak broken
                        stats['current_streak'] = 1
                else:
                    # First entry or new streak
                    stats['current_streak'] = 1
                
                stats['last_entry_date'] = result['timestamp']
                stats['best_streak'] = max(stats.get('best_streak', 0), stats.get('current_streak', 0))
                
                # Calculate XP
                xp_earned = calculate_xp(result, is_streak_bonus)
                stats['total_xp'] = stats.get('total_xp', 0) + xp_earned
                stats['total_entries'] = stats.get('total_entries', 0) + 1
                
                # Update level
                new_level = get_level_from_xp(stats['total_xp'])
                level_up = new_level > stats.get('level', 1)
                stats['level'] = new_level
                
                # Check for new badges
                new_badges = check_badges(stats, st.session_state.mood_history + [result])
                if new_badges:
                    stats['badges'] = list(set(stats.get('badges', []) + new_badges))
                
                # Save entry to Supabase if authenticated, otherwise to session
                user_id = get_current_user_id()
                is_guest = is_guest_mode()
                
                if user_id and not is_guest:
                    try:
                        supabase = st.session_state.get('supabase_client') or get_supabase_client()
                        save_mood_entry(user_id, result, supabase)
                        # Reload history from Supabase
                        st.session_state.mood_history = get_user_entries(user_id, supabase)
                    except Exception as e:
                        st.error(f"Error saving entry: {str(e)}")
                        # Fallback to session
                        st.session_state.mood_history.append(result)
                else:
                    # Guest mode: save to session
                    st.session_state.mood_history.append(result)
                
                # Phase 2: Check for challenge completion
                completed_challenges = check_challenge_completion(stats, st.session_state.mood_history)
                challenge_xp = 0
                for challenge in completed_challenges:
                    challenge_xp += challenge['xp_reward']
                    stats['total_xp'] += challenge['xp_reward']
                
                # Recalculate level after challenge XP
                if challenge_xp > 0:
                    new_level = get_level_from_xp(stats['total_xp'])
                    if new_level > stats['level']:
                        level_up = True
                        stats['level'] = new_level
                
                # Phase 2: Check for milestones
                new_milestones = check_milestones(stats, st.session_state.mood_history)
                if new_milestones:
                    stats['milestones'] = list(set(stats.get('milestones', []) + new_milestones))
                
                # Update and save stats
                st.session_state.user_stats = stats
                save_user_stats(stats)
                
                st.success("Analysis complete!")
                
                # Show XP earned
                if xp_earned > 0:
                    st.info(f"✨ You earned {xp_earned} XP!")
                
                # Phase 2: Show challenge completion
                if completed_challenges:
                    for challenge in completed_challenges:
                        st.success(f"🎯 Challenge Complete: {challenge['definition']['emoji']} {challenge['definition']['name']} - +{challenge['xp_reward']} XP!")
                    if challenge_xp > 0:
                        st.info(f"🎁 Total Challenge XP: {challenge_xp} XP!")
                
                # Show level up
                if level_up:
                    st.balloons()
                    st.success(f"🎉 Level Up! You're now Level {stats['level']}!")
                
                # Phase 2: Show milestone celebrations
                if new_milestones:
                    for milestone_id in new_milestones:
                        milestone = MILESTONES.get(milestone_id, {})
                        st.balloons()
                        st.success(f"🌟 Milestone Achieved: {milestone.get('emoji', '⭐')} {milestone.get('name', milestone_id)}! {milestone.get('message', 'Congratulations!')}")
                
                # Show new badges
                if new_badges:
                    for badge_id in new_badges:
                        badge = BADGES.get(badge_id, {})
                        st.success(f"🏆 New Badge Unlocked: {badge.get('emoji', '🏅')} {badge.get('name', badge_id)} - {badge.get('description', '')}")
                
                # Display results in a card
                sentiment = result['sentiment']
                color = SENTIMENT_COLORS.get(sentiment, "#808080")
                
                st.markdown("---")
                st.markdown("""
                <div style='background: white; padding: 20px; border-radius: 10px; margin-bottom: 20px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);'>
                    <h2 style='margin: 0; color: #333333; font-size: 22px;'>📊 Analysis Results</h2>
                </div>
                """, unsafe_allow_html=True)
                
                # Sentiment and warmth score
                col_a, col_b = st.columns(2)
                with col_a:
                    st.markdown(f"""
                    <div style='background: white; padding: 15px; border-radius: 8px; margin-bottom: 15px; box-shadow: 0 2px 4px rgba(0,0,0,0.1);'>
                        <p style='margin: 0; color: #555555; font-size: 14px;'>Sentiment</p>
                        <h3 style='margin: 5px 0 0 0; color: #333333; font-size: 20px;'>{sentiment.title()}</h3>
                    </div>
                    """, unsafe_allow_html=True)
                with col_b:
                    warmth_color = get_warmth_color(result['warmth_score'])
                    st.markdown(f"""
                    <div style='background: white; padding: 15px; border-radius: 8px; margin-bottom: 15px; box-shadow: 0 2px 4px rgba(0,0,0,0.1);'>
                        <p style='margin: 0; color: #555555; font-size: 14px;'>Warmth Score</p>
                        <h3 style='margin: 5px 0 0 0; color: #333333; font-size: 20px;'>{result['warmth_score']}/100</h3>
                    </div>
                    """, unsafe_allow_html=True)
                
                # Keywords as tags
                st.markdown("""
                <div style='background: white; padding: 12px 15px; border-radius: 8px; margin-bottom: 10px; box-shadow: 0 2px 4px rgba(0,0,0,0.1);'>
                    <p style='margin: 0; color: #333333; font-size: 14px; font-weight: bold;'>Keywords</p>
                </div>
                """, unsafe_allow_html=True)
                keyword_cols = st.columns(len(result['keywords']))
                for i, keyword in enumerate(result['keywords']):
                    with keyword_cols[i]:
                        st.markdown(f"""
                        <div style='background: white; padding: 10px; border-radius: 8px; 
                                  text-align: center; margin: 5px; box-shadow: 0 2px 4px rgba(0,0,0,0.1);'>
                            <span style='color: #333333; font-weight: bold;'>{keyword}</span>
                        </div>
                        """, unsafe_allow_html=True)
                
                # Heart-warming message
                st.markdown("---")
                st.markdown(f"""
                <div style='background: white; padding: 20px; border-radius: 10px; margin-bottom: 20px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);'>
                    <h3 style='margin: 0 0 10px 0; color: #333333; font-size: 18px;'>💝 Message for You</h3>
                    <p style='margin: 0; color: #333333; font-size: 15px; line-height: 1.6;'>{result['message']}</p>
                </div>
                """, unsafe_allow_html=True)
                
            except ValueError as e:
                st.error(f"Configuration error: {str(e)}")
                st.info("Please make sure OPENAI_API_KEY is set in your .env file.")
            except Exception as e:
                st.error(f"Error: {str(e)}")
                st.info("Please check your API key and try again.")

# Additional views
st.markdown("---")
st.markdown("""
<div style='background: white; padding: 20px; border-radius: 10px; margin-bottom: 20px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);'>
    <h2 style='margin: 0; color: #333333; font-size: 24px;'>📈 Additional Views</h2>
</div>
""", unsafe_allow_html=True)

# Tab names mapping
tab_names = ["Quick Dashboard", "Previous Entries", "Keyword Cloud", "Weekly Summary", "Achievement Gallery", "Progress Visualizations", "Data Export"]
tab_keys = ["dashboard", "entries", "keyword", "weekly", "achievement", "progress", "export"]

# Get active tab from query parameters
query_params = st.query_params
active_tab_key = query_params.get("tab", None)

# Determine which tab should be active
if active_tab_key and active_tab_key in tab_keys:
    active_tab_index = tab_keys.index(active_tab_key)
else:
    active_tab_index = 0

# Store in session state for reference
st.session_state.active_tab_index = active_tab_index

# Add JavaScript to track tab clicks and restore tab on page load
st.markdown(f"""
<script>
    (function() {{
        // Function to update URL with tab parameter
        function updateTabInURL(tabIndex) {{
            const tabKeys = ['dashboard', 'entries', 'keyword', 'weekly', 'achievement', 'progress', 'export'];
            if (tabIndex >= 0 && tabIndex < tabKeys.length) {{
                const params = new URLSearchParams(window.location.search);
                params.set('tab', tabKeys[tabIndex]);
                const newURL = window.location.pathname + '?' + params.toString();
                window.history.replaceState({{}}, '', newURL);
            }}
        }}
        
        // Restore tab from URL parameter on page load
        function restoreTab() {{
            const urlParams = new URLSearchParams(window.location.search);
            const tabParam = urlParams.get('tab');
            if (tabParam) {{
                const tabKeys = ['dashboard', 'entries', 'keyword', 'weekly', 'achievement', 'progress', 'export'];
                const tabIndex = tabKeys.indexOf(tabParam);
                if (tabIndex >= 0) {{
                    // Wait for tabs to be rendered, then click the correct one
                    const checkTabs = setInterval(function() {{
                        const tabs = document.querySelectorAll('[data-testid="stTab"]');
                        if (tabs && tabs.length > 0 && tabs[tabIndex]) {{
                            clearInterval(checkTabs);
                            // Check if tab is not already active
                            const isActive = tabs[tabIndex].getAttribute('aria-selected') === 'true';
                            if (!isActive) {{
                                tabs[tabIndex].click();
                            }}
                        }}
                    }}, 50);
                    
                    // Stop checking after 2 seconds
                    setTimeout(function() {{
                        clearInterval(checkTabs);
                    }}, 2000);
                }}
            }}
        }}
        
        // Run on page load
        if (document.readyState === 'loading') {{
            document.addEventListener('DOMContentLoaded', restoreTab);
        }} else {{
            restoreTab();
        }}
        
        // Monitor tab clicks after tabs are rendered
        setTimeout(function() {{
            const tabs = document.querySelectorAll('[data-testid="stTab"]');
            tabs.forEach(function(tab, index) {{
                // Remove existing listeners to avoid duplicates
                const newTab = tab.cloneNode(true);
                tab.parentNode.replaceChild(newTab, tab);
                
                // Add click listener
                newTab.addEventListener('click', function() {{
                    updateTabInURL(index);
                }});
            }});
        }}, 300);
    }})();
</script>
""", unsafe_allow_html=True)

view_tabs = st.tabs(tab_names)

# Tab 1: Quick Dashboard
with view_tabs[0]:
    if st.session_state.mood_history:
        st.markdown("""
        <div style='background: white; padding: 15px; border-radius: 10px; margin-bottom: 15px; box-shadow: 0 2px 4px rgba(0,0,0,0.1);'>
            <h3 style='margin: 0; color: #333333; font-size: 18px;'>📊 Quick Dashboard</h3>
        </div>
        """, unsafe_allow_html=True)
        latest = st.session_state.mood_history[-1]
        df = pd.DataFrame(st.session_state.mood_history)
        stats = st.session_state.user_stats
        
        # Last mood (both sentiment and score)
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            sentiment = latest.get('sentiment', 'N/A')
            st.markdown(f"""
            <div style='background: white; padding: 15px; border-radius: 8px; margin-bottom: 10px; box-shadow: 0 2px 4px rgba(0,0,0,0.1);'>
                <p style='margin: 0; color: #555555; font-size: 12px;'>Last Mood</p>
                <h2 style='margin: 5px 0 0 0; color: #333333; font-size: 24px;'>{sentiment.title()}</h2>
                <p style='margin: 5px 0 0 0; color: #555555; font-size: 14px;'>Score: {latest.get('warmth_score', 0)}/100</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            # Top 3 keywords
            all_keywords = []
            for entry in st.session_state.mood_history:
                all_keywords.extend(entry.get('keywords', []))
            
            keyword_counts = pd.Series(all_keywords).value_counts()
            top_keywords = keyword_counts.head(3).index.tolist()
            
            keywords_html = '<br>'.join([f"{i}. {keyword}" for i, keyword in enumerate(top_keywords, 1)])
            st.markdown(f"""
            <div style='background: white; padding: 15px; border-radius: 8px; margin-bottom: 10px; box-shadow: 0 2px 4px rgba(0,0,0,0.1);'>
                <p style='margin: 0; color: #555555; font-size: 12px;'>Top Keywords</p>
                <p style='margin: 5px 0 0 0; color: #333333; font-size: 14px;'>{keywords_html if top_keywords else 'None yet'}</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            # Average score
            avg_score = df['warmth_score'].mean()
            st.markdown(f"""
            <div style='background: white; padding: 15px; border-radius: 8px; margin-bottom: 10px; box-shadow: 0 2px 4px rgba(0,0,0,0.1);'>
                <p style='margin: 0; color: #555555; font-size: 12px;'>Average Score</p>
                <h2 style='margin: 5px 0 0 0; color: #333333; font-size: 24px;'>{avg_score:.1f}</h2>
            </div>
            """, unsafe_allow_html=True)
        
        with col4:
            # Gamification stats
            st.markdown(f"""
            <div style='background: white; padding: 15px; border-radius: 8px; margin-bottom: 10px; box-shadow: 0 2px 4px rgba(0,0,0,0.1);'>
                <p style='margin: 0; color: #555555; font-size: 12px;'>Your Level</p>
                <h2 style='margin: 5px 0 0 0; color: #333333; font-size: 24px;'>Level {stats.get('level', 1)}</h2>
                <p style='margin: 5px 0 0 0; color: #555555; font-size: 14px;'>{stats.get('total_xp', 0)} XP</p>
            </div>
            """, unsafe_allow_html=True)
        
        # Latest message
        st.markdown("---")
        st.markdown(f"""
        <div style='background: white; padding: 20px; border-radius: 10px; margin-bottom: 20px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);'>
            <h3 style='margin: 0 0 10px 0; color: #333333; font-size: 18px;'>💝 Latest Message</h3>
            <p style='margin: 0; color: #333333; font-size: 15px; line-height: 1.6;'>{latest.get('message', 'N/A')}</p>
        </div>
        """, unsafe_allow_html=True)
        
    else:
        st.info("No data available for dashboard.")

# Tab 2: Previous Entries (with Search & Filter)
with view_tabs[1]:
    if st.session_state.mood_history:
        st.markdown(f"""
        <div style='background: white; padding: 12px 15px; border-radius: 8px; margin-bottom: 15px; box-shadow: 0 2px 4px rgba(0,0,0,0.1);'>
            <p style='margin: 0; color: #333333; font-size: 16px;'><strong>Total entries:</strong> {len(st.session_state.mood_history)}</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Search & Filter Section
        st.markdown("""
        <div style='background: white; padding: 15px; border-radius: 10px; margin-bottom: 15px; box-shadow: 0 2px 4px rgba(0,0,0,0.1);'>
            <h3 style='margin: 0 0 10px 0; color: #333333; font-size: 18px;'>🔍 Search & Filter</h3>
        </div>
        """, unsafe_allow_html=True)
        
        col_search1, col_search2, col_search3 = st.columns(3)
        
        with col_search1:
            search_keyword = st.text_input("🔎 Search by text", placeholder="Search in your entries...", key="search_keyword")
        
        with col_search2:
            sentiment_filter = st.selectbox(
                "😊 Filter by sentiment",
                ["All", "Very Positive", "Positive", "Neutral", "Negative", "Very Negative"],
                key="sentiment_filter"
            )
        
        with col_search3:
            sort_by = st.selectbox(
                "📊 Sort by",
                ["Date (Newest)", "Date (Oldest)", "Warmth Score (High)", "Warmth Score (Low)"],
                key="sort_by"
            )
        
        # Date range filter - use two separate inputs for clarity
        st.markdown("**📅 Date Range Filter:**")
        col_start, col_end = st.columns(2)
        with col_start:
            start_date_filter = st.date_input("From", value=None, key="start_date_filter")
        with col_end:
            end_date_filter = st.date_input("To", value=None, key="end_date_filter")
        
        # Filter entries
        filtered_entries = st.session_state.mood_history.copy()
        
        # Text search - only search in user's actual input text
        if search_keyword and search_keyword.strip():
            search_lower = search_keyword.lower().strip()
            filtered_entries = [
                e for e in filtered_entries
                if e.get('user_text', '') and search_lower in str(e.get('user_text', '')).lower()
            ]
        
        # Sentiment filter
        if sentiment_filter != "All":
            sentiment_map = {
                "Very Positive": "very positive",
                "Positive": "positive",
                "Neutral": "neutral",
                "Negative": "negative",
                "Very Negative": "very negative"
            }
            target_sentiment = sentiment_map.get(sentiment_filter, "")
            filtered_entries = [e for e in filtered_entries if e.get('sentiment', '').lower() == target_sentiment]
        
        # Date range filter
        if start_date_filter and end_date_filter:
            try:
                start_date = datetime.combine(start_date_filter, datetime.min.time())
                end_date = datetime.combine(end_date_filter, datetime.max.time())
                
                # Ensure start_date is before end_date
                if start_date > end_date:
                    start_date, end_date = end_date, start_date
                
                filtered_entries = [
                    e for e in filtered_entries
                    if e.get('timestamp') and start_date <= datetime.fromisoformat(e.get('timestamp', '')) <= end_date
                ]
            except (ValueError, TypeError, AttributeError) as e:
                st.warning(f"Date filter error: {str(e)}")
        
        # Sort entries
        try:
            if sort_by == "Date (Newest)":
                filtered_entries.sort(key=lambda x: datetime.fromisoformat(x.get('timestamp', '')) if x.get('timestamp') else datetime.min, reverse=True)
            elif sort_by == "Date (Oldest)":
                filtered_entries.sort(key=lambda x: datetime.fromisoformat(x.get('timestamp', '')) if x.get('timestamp') else datetime.max)
            elif sort_by == "Warmth Score (High)":
                filtered_entries.sort(key=lambda x: x.get('warmth_score', 0), reverse=True)
            elif sort_by == "Warmth Score (Low)":
                filtered_entries.sort(key=lambda x: x.get('warmth_score', 0))
        except Exception as e:
            st.warning(f"Sorting error: {str(e)}")
        
        # Display filtered count
        st.info(f"Showing {len(filtered_entries)} of {len(st.session_state.mood_history)} entries")
        
        # Show filtered entries
        if filtered_entries:
            for entry in filtered_entries:
                sentiment = entry.get('sentiment', 'N/A')
                color = SENTIMENT_COLORS.get(sentiment, "#808080")
                warmth_color = get_warmth_color(entry.get('warmth_score', 50))
                
                # Format timestamp
                try:
                    timestamp = datetime.fromisoformat(entry.get('timestamp', ''))
                    formatted_time = timestamp.strftime("%Y-%m-%d %H:%M:%S")
                except:
                    formatted_time = entry.get('timestamp', 'N/A')
                
                st.markdown(f"""
                <div style='background: white; padding: 20px; border-radius: 10px; margin-bottom: 20px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);'>
                    <h3 style='margin: 0 0 15px 0; color: #333333; font-size: 16px;'>{formatted_time}</h3>
                    <p style='margin: 0 0 10px 0; color: #333333; font-size: 14px;'><strong>Text:</strong> {entry.get('user_text', 'N/A')}</p>
                    <p style='margin: 0 0 10px 0; color: #333333; font-size: 14px;'><strong>Sentiment:</strong> {sentiment.title()} | <strong>Warmth Score:</strong> {entry.get('warmth_score', 0)}/100</p>
                    <p style='margin: 0 0 10px 0; color: #333333; font-size: 14px;'><strong>Keywords:</strong> {', '.join(entry.get('keywords', []))}</p>
                    <p style='margin: 0; color: #333333; font-size: 14px;'><strong>Message:</strong> {entry.get('message', 'N/A')}</p>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.warning("No entries match your search criteria.")
    else:
        st.markdown("""
        <div style='background: white; padding: 20px; border-radius: 10px; margin-bottom: 20px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);'>
            <p style='margin: 0; color: #333333; font-size: 14px;'>No previous entries. Start analyzing your feelings!</p>
        </div>
        """, unsafe_allow_html=True)

# Tab 3: Keyword Cloud (using user input words)
with view_tabs[2]:
    if st.session_state.mood_history:
        with st.spinner("Generating word cloud..."):
            # Extract words from user input text, filtered by sentiment
            positive_words = []
            negative_words = []
            
            for entry in st.session_state.mood_history:
                sentiment = entry.get('sentiment', 'neutral')
                user_text = entry.get('user_text', '')
                
                # Extract meaningful words from user input
                words = extract_words_from_text(user_text)
                
                if sentiment in ['positive', 'very positive']:
                    positive_words.extend(words)
                elif sentiment in ['negative', 'very negative']:
                    negative_words.extend(words)
            
            # Choose which to display (whichever has more data)
            words_to_use = positive_words if len(positive_words) >= len(negative_words) else negative_words
            
            if words_to_use:
                sentiment_label = "Positive" if len(positive_words) >= len(negative_words) else "Negative"
                st.markdown(f"""
                <div style='background: white; padding: 15px; border-radius: 10px; margin-bottom: 15px; box-shadow: 0 2px 4px rgba(0,0,0,0.1);'>
                    <h3 style='margin: 0; color: #333333; font-size: 18px;'>Keyword Cloud - {sentiment_label} Sentiments (from your actual input)</h3>
                </div>
                """, unsafe_allow_html=True)
                
                # Create word cloud from user's actual words
                text = ' '.join(words_to_use)
                wordcloud = WordCloud(width=800, height=400, 
                                    background_color='white',
                                    colormap='viridis',
                                    max_words=50).generate(text)
                
                fig, ax = plt.subplots(figsize=(10, 5))
                ax.imshow(wordcloud, interpolation='bilinear')
                ax.axis('off')
                st.pyplot(fig)
                plt.close()
            else:
                st.info("Not enough words to generate word cloud.")
    else:
        st.info("No data available for keyword cloud.")

# Tab 4: Weekly Summary
with view_tabs[3]:
    if st.session_state.mood_history:
        st.markdown("""
        <div style='background: white; padding: 15px; border-radius: 10px; margin-bottom: 15px; box-shadow: 0 2px 4px rgba(0,0,0,0.1);'>
            <h3 style='margin: 0; color: #333333; font-size: 18px;'>📊 Weekly Summary</h3>
        </div>
        """, unsafe_allow_html=True)
        with st.spinner("Generating weekly summary..."):
            df = pd.DataFrame(st.session_state.mood_history)
            df['timestamp'] = pd.to_datetime(df['timestamp'])
            df['date'] = df['timestamp'].dt.date
            df['week'] = df['timestamp'].dt.to_period('W')
            
            # Bar chart of sentiment distribution
            sentiment_counts = df['sentiment'].value_counts()
            
            fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5), facecolor='white')
            
            # Modern sentiment distribution bar chart
            colors = [SENTIMENT_COLORS.get(s, '#808080') for s in sentiment_counts.index]
            bars = ax1.bar(sentiment_counts.index, sentiment_counts.values, color=colors, 
                          edgecolor='white', linewidth=2, alpha=0.9)
            ax1.set_facecolor('white')
            ax1.spines['top'].set_visible(False)
            ax1.spines['right'].set_visible(False)
            ax1.spines['left'].set_color('#e0e0e0')
            ax1.spines['bottom'].set_color('#e0e0e0')
            ax1.set_xlabel('Sentiment', fontsize=11, fontweight=600, color='#666')
            ax1.set_ylabel('Count', fontsize=11, fontweight=600, color='#666')
            ax1.set_title('Sentiment Distribution', fontsize=14, fontweight=700, color='#333', pad=15)
            ax1.tick_params(axis='x', rotation=45)
            ax1.grid(False)
            
            # Modern weekly average chart
            weekly_avg = df.groupby('week')['warmth_score'].mean()
            ax2.plot(range(len(weekly_avg)), weekly_avg.values, 
                    marker='o', linewidth=3, markersize=8, color='#667eea',
                    markerfacecolor='white', markeredgewidth=2, markeredgecolor='#667eea',
                    zorder=3)
            ax2.fill_between(range(len(weekly_avg)), weekly_avg.values, 
                            alpha=0.2, color='#667eea', zorder=1)
            ax2.set_facecolor('white')
            ax2.spines['top'].set_visible(False)
            ax2.spines['right'].set_visible(False)
            ax2.spines['left'].set_color('#e0e0e0')
            ax2.spines['bottom'].set_color('#e0e0e0')
            ax2.set_xlabel('Week', fontsize=11, fontweight=600, color='#666')
            ax2.set_ylabel('Average Warmth Score', fontsize=11, fontweight=600, color='#666')
            ax2.set_title('Average Warmth Score Over Time', fontsize=14, fontweight=700, color='#333', pad=15)
            ax2.set_xticks(range(len(weekly_avg)))
            ax2.set_xticklabels([str(w) for w in weekly_avg.index], rotation=45, ha='right')
            ax2.grid(False)
            ax2.axhline(y=50, color='#e0e0e0', linestyle='--', linewidth=1, alpha=0.5, zorder=0)
            
            plt.tight_layout()
            st.pyplot(fig, use_container_width=True)
            plt.close()
            
            # Display average warmth score
            overall_avg = df['warmth_score'].mean()
            st.metric("Overall Average Warmth Score", f"{overall_avg:.1f}")
    else:
        st.info("No data available for weekly summary.")

# Tab 5: Achievement Gallery (Phase 2)
with view_tabs[4]:
    st.markdown("""
    <div style='background: white; padding: 20px; border-radius: 10px; margin-bottom: 20px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);'>
        <h2 style='margin: 0; color: #333333; font-size: 24px;'>🏆 Achievement Gallery</h2>
        <p style='margin: 10px 0 0 0; color: #333333; font-size: 14px;'>View all your badges and achievements!</p>
    </div>
    """, unsafe_allow_html=True)
    
    stats = st.session_state.user_stats
    earned_badges = set(stats.get('badges', []))
    achieved_milestones = set(stats.get('milestones', []))
    
    # Show earned badges
    st.markdown("""
    <div style='background: white; padding: 12px 15px; border-radius: 8px; margin-bottom: 15px; box-shadow: 0 2px 4px rgba(0,0,0,0.1);'>
        <h3 style='margin: 0; color: #333333; font-size: 18px;'>Badges</h3>
    </div>
    """, unsafe_allow_html=True)
    if earned_badges:
        cols = st.columns(3)
        for idx, badge_id in enumerate(sorted(earned_badges)):
            badge = BADGES.get(badge_id, {})
            with cols[idx % 3]:
                st.markdown(f"""
                <div style='background: white; padding: 20px; border-radius: 10px; 
                            margin: 10px 0; text-align: center; box-shadow: 0 4px 6px rgba(0,0,0,0.1);'>
                    <h2 style='font-size: 32px; margin: 0;'>{badge.get('emoji', '🏅')}</h2>
                    <h4 style='margin: 10px 0 5px 0; color: #333333; font-size: 16px;'>{badge.get('name', badge_id)}</h4>
                    <p style='font-size: 0.9em; color: #555555; margin: 0;'>{badge.get('description', '')}</p>
                </div>
                """, unsafe_allow_html=True)
    else:
        st.info("No badges earned yet. Keep logging to earn badges!")
    
    # Show locked badges
    all_badge_ids = set(BADGES.keys())
    locked_badges = all_badge_ids - earned_badges
    
    if locked_badges:
        st.markdown("---")
        st.markdown("""
        <div style='background: white; padding: 12px 15px; border-radius: 8px; margin-bottom: 15px; box-shadow: 0 2px 4px rgba(0,0,0,0.1);'>
            <h3 style='margin: 0; color: #333333; font-size: 18px;'>Locked Badges</h3>
            <p style='margin: 5px 0 0 0; color: #555555; font-size: 12px;'>Keep progressing to unlock these badges!</p>
        </div>
        """, unsafe_allow_html=True)
        cols = st.columns(3)
        for idx, badge_id in enumerate(sorted(locked_badges)):
            badge = BADGES.get(badge_id, {})
            with cols[idx % 3]:
                st.markdown(f"""
                <div style='background: white; padding: 20px; border-radius: 10px; 
                            margin: 10px 0; text-align: center; box-shadow: 0 4px 6px rgba(0,0,0,0.1); opacity: 0.5;'>
                    <h2 style='font-size: 32px; margin: 0;'>{badge.get('emoji', '🏅')}</h2>
                    <h4 style='margin: 10px 0 5px 0; color: #333333; font-size: 16px;'>{badge.get('name', badge_id)}</h4>
                    <p style='font-size: 0.9em; color: #555555; margin: 0;'>{badge.get('description', '')}</p>
                    <p style='font-size: 0.8em; color: #777777; margin: 5px 0 0 0;'>🔒 Locked</p>
                </div>
                """, unsafe_allow_html=True)
    
    # Show milestones
    st.markdown("---")
    st.markdown("""
    <div style='background: white; padding: 12px 15px; border-radius: 8px; margin-bottom: 15px; box-shadow: 0 2px 4px rgba(0,0,0,0.1);'>
        <h3 style='margin: 0; color: #333333; font-size: 18px;'>Milestones Achieved</h3>
    </div>
    """, unsafe_allow_html=True)
    if achieved_milestones:
        for milestone_id in sorted(achieved_milestones):
            milestone = MILESTONES.get(milestone_id, {})
            st.markdown(f"""
            <div style='background: white; padding: 15px; border-radius: 8px; margin-bottom: 10px; box-shadow: 0 2px 4px rgba(0,0,0,0.1);'>
                <p style='margin: 0; color: #333333; font-size: 15px;'><strong>{milestone.get('emoji', '⭐')} {milestone.get('name', milestone_id)}</strong> - {milestone.get('message', '')}</p>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div style='background: white; padding: 15px; border-radius: 8px; margin-bottom: 10px; box-shadow: 0 2px 4px rgba(0,0,0,0.1);'>
            <p style='margin: 0; color: #555555; font-size: 14px;'>No milestones achieved yet. Keep progressing!</p>
        </div>
        """, unsafe_allow_html=True)

# Tab 6: Progress Visualizations (Phase 2)
with view_tabs[5]:
    st.markdown("""
    <div style='background: white; padding: 20px; border-radius: 10px; margin-bottom: 20px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);'>
        <h2 style='margin: 0; color: #333333; font-size: 24px;'>📊 Progress Visualizations</h2>
    </div>
    """, unsafe_allow_html=True)
    
    stats = st.session_state.user_stats
    history = st.session_state.mood_history
    
    if history:
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            <div style='background: white; padding: 12px 15px; border-radius: 8px; margin-bottom: 15px; box-shadow: 0 2px 4px rgba(0,0,0,0.1);'>
                <h3 style='margin: 0; color: #333333; font-size: 16px;'>XP Progress Over Time</h3>
            </div>
            """, unsafe_allow_html=True)
            if history:
                # Calculate cumulative XP over time
                df = pd.DataFrame(history)
                df['timestamp'] = pd.to_datetime(df['timestamp'])
                df = df.sort_values('timestamp')
                
                cumulative_xp = []
                total = 0
                for _, row in df.iterrows():
                    entry_xp = calculate_xp(row.to_dict(), False)  # Approximate
                    total += entry_xp
                    cumulative_xp.append(total)
                
                df['cumulative_xp'] = cumulative_xp
                
                fig, ax = plt.subplots(figsize=(10, 5), facecolor='white')
                ax.plot(df['timestamp'], df['cumulative_xp'], 
                       linewidth=3, color='#667eea', marker='o', markersize=8,
                       markerfacecolor='white', markeredgewidth=2, markeredgecolor='#667eea',
                       zorder=3)
                ax.fill_between(df['timestamp'], df['cumulative_xp'], 
                               alpha=0.2, color='#667eea', zorder=1)
                ax.set_facecolor('white')
                ax.spines['top'].set_visible(False)
                ax.spines['right'].set_visible(False)
                ax.spines['left'].set_color('#e0e0e0')
                ax.spines['bottom'].set_color('#e0e0e0')
                ax.set_xlabel('Date', fontsize=11, fontweight=600, color='#666')
                ax.set_ylabel('Cumulative XP', fontsize=11, fontweight=600, color='#666')
                ax.set_title('XP Progress Over Time', fontsize=14, fontweight=700, color='#333', pad=15)
                ax.grid(False)
                plt.xticks(rotation=45, ha='right')
                plt.tight_layout()
                st.pyplot(fig, use_container_width=True)
                plt.close()
        
        with col2:
            st.markdown("""
            <div style='background: white; padding: 12px 15px; border-radius: 8px; margin-bottom: 15px; box-shadow: 0 2px 4px rgba(0,0,0,0.1);'>
                <h3 style='margin: 0; color: #333333; font-size: 16px;'>Level Progression</h3>
            </div>
            """, unsafe_allow_html=True)
            if history:
                # Calculate level over time
                df = pd.DataFrame(history)
                df['timestamp'] = pd.to_datetime(df['timestamp'])
                df = df.sort_values('timestamp')
                
                levels = []
                cumulative_xp = 0
                for _, row in df.iterrows():
                    entry_xp = calculate_xp(row.to_dict(), False)  # Approximate
                    cumulative_xp += entry_xp
                    level = get_level_from_xp(cumulative_xp)
                    levels.append(level)
                
                df['level'] = levels
                
                fig, ax = plt.subplots(figsize=(10, 5), facecolor='white')
                ax.plot(df['timestamp'], df['level'], 
                       linewidth=3, color='#ff6b6b', marker='o', markersize=8,
                       markerfacecolor='white', markeredgewidth=2, markeredgecolor='#ff6b6b',
                       zorder=3)
                ax.fill_between(df['timestamp'], df['level'], 
                               alpha=0.2, color='#ff6b6b', zorder=1)
                ax.set_facecolor('white')
                ax.spines['top'].set_visible(False)
                ax.spines['right'].set_visible(False)
                ax.spines['left'].set_color('#e0e0e0')
                ax.spines['bottom'].set_color('#e0e0e0')
                ax.set_xlabel('Date', fontsize=11, fontweight=600, color='#666')
                ax.set_ylabel('Level', fontsize=11, fontweight=600, color='#666')
                ax.set_title('Level Progression Over Time', fontsize=14, fontweight=700, color='#333', pad=15)
                ax.grid(False)
                plt.xticks(rotation=45, ha='right')
                plt.tight_layout()
                st.pyplot(fig, use_container_width=True)
                plt.close()
        
        st.markdown("---")
        
        col3, col4 = st.columns(2)
        
        with col3:
            st.markdown("""
            <div style='background: white; padding: 12px 15px; border-radius: 8px; margin-bottom: 15px; box-shadow: 0 2px 4px rgba(0,0,0,0.1);'>
                <h3 style='margin: 0; color: #333333; font-size: 16px;'>Challenge Completion Rate</h3>
            </div>
            """, unsafe_allow_html=True)
            challenges = get_daily_challenges(stats, history)
            completed_count = sum(1 for c in challenges.values() if c['completed'])
            total_count = len(challenges)
            
            if total_count > 0:
                completion_rate = (completed_count / total_count) * 100
                st.metric("Completion Rate", f"{completion_rate:.1f}%")
                st.progress(min(completion_rate / 100, 1.0))
                st.caption(f"{completed_count} of {total_count} challenges completed")
            else:
                st.info("No challenges available")
        
        with col4:
            st.markdown("""
            <div style='background: white; padding: 12px 15px; border-radius: 8px; margin-bottom: 15px; box-shadow: 0 2px 4px rgba(0,0,0,0.1);'>
                <h3 style='margin: 0; color: #333333; font-size: 16px;'>Achievement Summary</h3>
            </div>
            """, unsafe_allow_html=True)
            badges_earned = len(stats.get('badges', []))
            badges_total = len(BADGES)
            milestones_achieved = len(stats.get('milestones', []))
            
            st.metric("Badges Earned", f"{badges_earned}/{badges_total}")
            st.progress(min(badges_earned / badges_total if badges_total > 0 else 0, 1.0))
            st.metric("Milestones", f"{milestones_achieved} achieved")
        
        # Progress bars for different stats
        st.markdown("---")
        st.markdown("""
        <div style='background: white; padding: 12px 15px; border-radius: 8px; margin-bottom: 15px; box-shadow: 0 2px 4px rgba(0,0,0,0.1);'>
            <h3 style='margin: 0; color: #333333; font-size: 18px;'>Overall Progress</h3>
        </div>
        """, unsafe_allow_html=True)
        
        col5, col6, col7 = st.columns(3)
        
        with col5:
            # XP Progress
            current_level = stats.get('level', 1)
            total_xp = stats.get('total_xp', 0)
            xp_for_next = xp_for_level(current_level + 1)
            xp_in_current = total_xp - xp_for_level(current_level) if current_level > 1 else total_xp
            xp_needed = xp_for_next - total_xp
            xp_progress = (xp_in_current / (xp_for_next - xp_for_level(current_level))) if current_level > 1 else (total_xp / xp_for_next)
            st.metric("Level Progress", f"{xp_progress:.1%}")
            st.progress(min(xp_progress, 1.0))
            st.caption(f"Level {current_level} → {current_level + 1}")
        
        with col6:
            # Streak Progress
            current_streak = stats.get('current_streak', 0)
            next_streak_milestone = 7 if current_streak < 7 else (14 if current_streak < 14 else 30)
            streak_progress = current_streak / next_streak_milestone if next_streak_milestone > 0 else 0
            st.metric("Streak Progress", f"{streak_progress:.1%}")
            st.progress(min(streak_progress, 1.0))
            st.caption(f"Current: {current_streak} days → {next_streak_milestone} days")
        
        with col7:
            # Entry Progress
            total_entries = len(history)
            next_entry_milestone = 10 if total_entries < 10 else (50 if total_entries < 50 else 100)
            entry_progress = total_entries / next_entry_milestone if next_entry_milestone > 0 else 0
            st.metric("Entry Progress", f"{entry_progress:.1%}")
            st.progress(min(entry_progress, 1.0))
            st.caption(f"Entries: {total_entries} → {next_entry_milestone}")
    else:
        st.info("No data available for progress visualizations. Start logging entries!")

# Tab 7: Data Export
with view_tabs[6]:
    st.markdown("""
    <div style='background: white; padding: 20px; border-radius: 10px; margin-bottom: 20px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);'>
        <h2 style='margin: 0; color: #333333; font-size: 24px;'>💾 Data Export</h2>
        <p style='margin: 10px 0 0 0; color: #333333; font-size: 14px;'>Export your data in various formats</p>
    </div>
    """, unsafe_allow_html=True)
    
    from export_import import export_to_csv, export_to_json, generate_pdf_report
    
    # Pre-generate all export files when this tab is opened
    if 'csv_data' not in st.session_state:
        st.session_state.csv_data = None
    if 'json_data' not in st.session_state:
        st.session_state.json_data = None
    if 'pdf_buffer' not in st.session_state:
        st.session_state.pdf_buffer = None
    if 'pdf_filename' not in st.session_state:
        st.session_state.pdf_filename = None
    
    # Generate exports automatically (only if not already generated)
    needs_generation = (
        st.session_state.csv_data is None or 
        st.session_state.json_data is None or 
        st.session_state.pdf_buffer is None
    )
    
    if needs_generation:
        with st.spinner("Preparing export files..."):
            # Generate CSV
            if st.session_state.csv_data is None:
                csv_data = export_to_csv(st.session_state.mood_history)
                st.session_state.csv_data = csv_data
            
            # Generate JSON
            if st.session_state.json_data is None:
                json_data = export_to_json(st.session_state.mood_history, st.session_state.user_stats)
                st.session_state.json_data = json_data
            
            # Generate PDF
            if st.session_state.pdf_buffer is None:
                try:
                    pdf_buffer = generate_pdf_report(st.session_state.mood_history, st.session_state.user_stats)
                    st.session_state.pdf_buffer = pdf_buffer
                    st.session_state.pdf_filename = f"mood_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
                except Exception as e:
                    st.error(f"Error generating PDF: {str(e)}")
                    st.session_state.pdf_buffer = None
                    st.session_state.pdf_filename = None
    
    st.markdown("""
    <div style='background: white; padding: 15px; border-radius: 10px; margin-bottom: 15px; box-shadow: 0 2px 4px rgba(0,0,0,0.1);'>
        <h3 style='margin: 0; color: #333333; font-size: 18px;'>Export Your Data</h3>
    <p style='margin: 5px 0 0 0; color: #555555; font-size: 12px;'>All export files are ready! Click the download buttons below.</p>
    </div>
    """, unsafe_allow_html=True)
    
    col_exp1, col_exp2, col_exp3 = st.columns(3)
    
    with col_exp1:
        if st.session_state.csv_data:
            st.download_button(
                label="📊 Download CSV",
                data=st.session_state.csv_data,
                file_name=f"mood_history_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                mime="text/csv",
                use_container_width=True,
                key="csv_download"
            )
        else:
            st.info("No data to export")
    
    with col_exp2:
        if st.session_state.json_data:
            st.download_button(
                label="📄 Download JSON",
                data=st.session_state.json_data,
                file_name=f"mood_data_backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
                mime="application/json",
                use_container_width=True,
                key="json_download"
            )
        else:
            st.info("No data to export")
    
    with col_exp3:
        if st.session_state.pdf_buffer is not None and st.session_state.pdf_filename:
            st.download_button(
                label="📑 Download PDF",
                data=st.session_state.pdf_buffer,
                file_name=st.session_state.pdf_filename,
                mime="application/pdf",
                use_container_width=True,
                key="pdf_download"
            )
        else:
            st.info("PDF generation failed")
    

# Footer
st.markdown("---")
st.markdown("""
<div style='background: white; padding: 20px; border-radius: 10px; margin-top: 30px; box-shadow: 0 4px 6px rgba(0,0,0,0.1); text-align: center;'>
    <p style='margin: 0; color: #333333; font-size: 14px;'>Student Sentiment GPT - Your emotional well-being companion</p>
</div>
""", unsafe_allow_html=True)

