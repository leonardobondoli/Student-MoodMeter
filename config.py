"""
Configuration module for Supabase client initialization
"""
import os
from dotenv import load_dotenv
from supabase import create_client, Client

# Load environment variables
load_dotenv()

# Supabase configuration
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
SUPABASE_SERVICE_KEY = os.getenv("SUPABASE_SERVICE_KEY")  # Optional, for admin operations

def get_supabase_client() -> Client:
    """Initialize and return Supabase client"""
    if not SUPABASE_URL or not SUPABASE_KEY:
        raise ValueError(
            "Supabase credentials not found. Please set SUPABASE_URL and SUPABASE_KEY in your .env file."
        )
    
    return create_client(SUPABASE_URL, SUPABASE_KEY)

def get_supabase_service_client() -> Client:
    """Initialize and return Supabase service client (for admin operations)"""
    if not SUPABASE_URL or not SUPABASE_SERVICE_KEY:
        raise ValueError(
            "Supabase service credentials not found. Please set SUPABASE_URL and SUPABASE_SERVICE_KEY in your .env file."
        )
    
    return create_client(SUPABASE_URL, SUPABASE_SERVICE_KEY)

def is_supabase_configured() -> bool:
    """Check if Supabase is properly configured"""
    return bool(SUPABASE_URL and SUPABASE_KEY)

