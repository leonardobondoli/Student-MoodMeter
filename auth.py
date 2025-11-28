"""
Authentication module for Supabase authentication
"""
import streamlit as st
from supabase import Client
from config import get_supabase_client, is_supabase_configured
from datetime import datetime

def show_auth_page():
    """Display authentication page with login, register, and guest options"""
    st.title("💭 Student Sentiment GPT")
    st.markdown("### Welcome! Please choose an option to continue")
    
    if not is_supabase_configured():
        st.error("⚠️ Supabase is not configured. Please check your .env file.")
        st.info("You can continue as a guest, but your data will only be saved in this session.")
        if st.button("Continue as Guest", type="primary", use_container_width=True):
            st.session_state['authenticated'] = False
            st.session_state['user_id'] = None
            st.session_state['is_guest'] = True
            st.rerun()
        return
    
    tab1, tab2 = st.tabs(["🔐 Login", "📝 Register"])
    
    with tab1:
        st.subheader("Login")
        with st.form("login_form"):
            email = st.text_input("Email", placeholder="your.email@example.com")
            password = st.text_input("Password", type="password", placeholder="Enter your password")
            login_button = st.form_submit_button("Login", type="primary", use_container_width=True)
            
            if login_button:
                if not email or not password:
                    st.error("Please enter both email and password")
                else:
                    try:
                        supabase = get_supabase_client()
                        response = supabase.auth.sign_in_with_password({
                            "email": email,
                            "password": password
                        })
                        
                        if response.user:
                            st.session_state['authenticated'] = True
                            st.session_state['user_id'] = response.user.id
                            st.session_state['is_guest'] = False
                            st.session_state['user_email'] = response.user.email
                            st.session_state['supabase_client'] = supabase
                            
                            # Clear data_loaded flag to force reload of user data
                            if 'data_loaded' in st.session_state:
                                del st.session_state['data_loaded']
                                
                            st.success("✅ Login successful!")
                            st.rerun()
                    except Exception as e:
                        st.error(f"Login failed: {str(e)}")
    
    with tab2:
        st.subheader("Register")
        with st.form("register_form"):
            email = st.text_input("Email", placeholder="your.email@example.com")
            password = st.text_input("Password", type="password", placeholder="Create a password")
            confirm_password = st.text_input("Confirm Password", type="password", placeholder="Confirm your password")
            register_button = st.form_submit_button("Register", type="primary", use_container_width=True)
            
            if register_button:
                if not email or not password:
                    st.error("Please enter both email and password")
                elif password != confirm_password:
                    st.error("Passwords do not match")
                elif len(password) < 6:
                    st.error("Password must be at least 6 characters long")
                else:
                    try:
                        supabase = get_supabase_client()
                        response = supabase.auth.sign_up({
                            "email": email,
                            "password": password
                        })
                        
                        if response.user and response.session:
                            st.session_state['authenticated'] = True
                            st.session_state['user_id'] = response.user.id
                            st.session_state['is_guest'] = False
                            st.session_state['user_email'] = response.user.email
                            st.session_state['user_email'] = response.user.email
                            st.session_state['supabase_client'] = supabase
                            
                            # Clear data_loaded flag to force reload of user data
                            if 'data_loaded' in st.session_state:
                                del st.session_state['data_loaded']

                            
                            # Initialize user stats
                            from database import initialize_user_stats
                            initialize_user_stats(response.user.id, supabase)
                            
                            # Check if there's guest data to migrate
                            if st.session_state.get('mood_history') and len(st.session_state.mood_history) > 0:
                                st.info("🔄 Migrating your guest data to your account...")
                                # Migration will happen after app loads, to avoid circular imports
                                st.session_state['pending_migration'] = True
                                st.session_state['migration_entries'] = st.session_state.mood_history.copy()
                                st.session_state.mood_history = []
                                st.session_state.user_stats = {}
                            
                            st.success("✅ Registration successful! Welcome!")
                            
                            # Force a rerun to update the UI state immediately
                            st.rerun()
                        elif response.user:
                            # User created but no session (email confirmation required)
                            st.success("Okay thanks for signing up, now verify your email and then you're set! 📧")


                    except Exception as e:
                        st.error(f"Registration failed: {str(e)}")
    


def check_authentication():
    """Check if user is authenticated, refresh session if needed"""
    if not is_supabase_configured():
        # If Supabase not configured, allow guest mode
        if 'authenticated' not in st.session_state:
            st.session_state['authenticated'] = False
            st.session_state['is_guest'] = True
        return st.session_state.get('authenticated', False) or st.session_state.get('is_guest', False)
    
    # Check if in guest mode first (even when Supabase is configured)
    if st.session_state.get('is_guest'):
        return True
    
    # First, try to get existing session from Supabase (for page refresh)
    try:
        supabase = get_supabase_client()
        user = supabase.auth.get_user()
        if user and user.user:
            # Valid session found - restore session state
            st.session_state['authenticated'] = True
            st.session_state['user_id'] = user.user.id
            st.session_state['is_guest'] = False
            st.session_state['user_email'] = user.user.email
            st.session_state['supabase_client'] = supabase
            return True
    except:
        # No valid session in Supabase, check session state
        pass
    
    # Check if already authenticated in session state
    if st.session_state.get('authenticated') and st.session_state.get('user_id'):
        try:
            # Verify session is still valid
            supabase = get_supabase_client()
            user = supabase.auth.get_user()
            if user and user.user:
                st.session_state['supabase_client'] = supabase
                return True
        except:
            # Session expired, clear auth
            st.session_state['authenticated'] = False
            st.session_state['user_id'] = None
            st.session_state['user_email'] = None
    
    return False

def logout():
    """Logout user and clear session"""
    if st.session_state.get('supabase_client'):
        try:
            st.session_state['supabase_client'].auth.sign_out()
        except:
            pass
    
    # Clear session state
    st.session_state['authenticated'] = False
    st.session_state['user_id'] = None
    st.session_state['is_guest'] = False
    st.session_state['user_email'] = None
    st.session_state['supabase_client'] = None
    st.session_state['mood_history'] = []
    st.session_state['user_stats'] = {}
    
    st.rerun()

def get_current_user_id():
    """Get current user ID (authenticated user or None for guest)"""
    if st.session_state.get('authenticated') and st.session_state.get('user_id'):
        return st.session_state['user_id']
    return None

def is_guest_mode():
    """Check if user is in guest mode"""
    return st.session_state.get('is_guest', False)

