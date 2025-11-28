"""
Database operations module for Supabase
"""
from supabase import Client
from typing import List, Dict, Optional
from datetime import datetime
import json

def initialize_user_stats(user_id: str, supabase: Client):
    """Initialize user stats for a new user"""
    try:
        # Check if stats already exist
        result = supabase.table('user_stats').select('user_id').eq('user_id', user_id).execute()
        
        if not result.data:
            # Create initial stats
            initial_stats = {
                'user_id': user_id,
                'total_xp': 0,
                'level': 1,
                'current_streak': 0,
                'best_streak': 0,
                'badges': [],
                'challenges': {},
                'completed_challenges': [],
                'milestones': [],
                'total_entries': 0
            }
            supabase.table('user_stats').insert(initial_stats).execute()
    except Exception as e:
        print(f"Error initializing user stats: {e}")

def get_user_stats(user_id: str, supabase: Client) -> Dict:
    """Get user stats from Supabase"""
    try:
        result = supabase.table('user_stats').select('*').eq('user_id', user_id).execute()
        
        if result.data and len(result.data) > 0:
            stats = result.data[0]
            # Ensure all fields exist
            default_stats = {
                'total_xp': 0,
                'level': 1,
                'current_streak': 0,
                'best_streak': 0,
                'badges': [],
                'challenges': {},
                'completed_challenges': [],
                'milestones': [],
                'total_entries': 0
            }
            
            # Merge with defaults
            for key, value in default_stats.items():
                if key not in stats or stats[key] is None:
                    stats[key] = value
                # Parse JSON fields if they're strings
                elif key in ['badges', 'challenges', 'completed_challenges', 'milestones']:
                    if isinstance(stats[key], str):
                        try:
                            stats[key] = json.loads(stats[key])
                        except:
                            stats[key] = value
            
            return stats
        else:
            # Initialize if doesn't exist
            initialize_user_stats(user_id, supabase)
            return get_user_stats(user_id, supabase)
    except Exception as e:
        print(f"Error getting user stats: {e}")
        return {
            'total_xp': 0,
            'level': 1,
            'current_streak': 0,
            'best_streak': 0,
            'badges': [],
            'challenges': {},
            'completed_challenges': [],
            'milestones': [],
            'total_entries': 0
        }

def update_user_stats(user_id: str, stats: Dict, supabase: Client):
    """Update user stats in Supabase"""
    try:
        # Prepare stats for database (Supabase handles JSONB automatically)
        db_stats = {
            'user_id': user_id,
            'total_xp': stats.get('total_xp', 0),
            'level': stats.get('level', 1),
            'current_streak': stats.get('current_streak', 0),
            'best_streak': stats.get('best_streak', 0),
            'badges': stats.get('badges', []),  # Supabase handles JSON automatically
            'challenges': stats.get('challenges', {}),
            'completed_challenges': stats.get('completed_challenges', []),
            'milestones': stats.get('milestones', []),
            'last_entry_date': stats.get('last_entry_date'),
            'total_entries': stats.get('total_entries', 0)
        }
        
        # Use upsert to insert or update
        supabase.table('user_stats').upsert(db_stats).execute()
    except Exception as e:
        print(f"Error updating user stats: {e}")
        raise

def get_user_entries(user_id: str, supabase: Client, limit: Optional[int] = None) -> List[Dict]:
    """Get mood entries for a user from Supabase"""
    try:
        query = supabase.table('mood_entries').select('*').eq('user_id', user_id).order('created_at', desc=True)
        
        if limit:
            query = query.limit(limit)
        
        result = query.execute()
        
        if result.data:
            # Convert database format to app format
            entries = []
            for entry in result.data:
                # Parse JSON fields
                keywords = entry.get('keywords', [])
                if isinstance(keywords, str):
                    try:
                        keywords = json.loads(keywords)
                    except:
                        keywords = []
                
                entries.append({
                    'user_text': entry.get('user_text', ''),
                    'sentiment': entry.get('sentiment', 'neutral'),
                    'keywords': keywords if isinstance(keywords, list) else [],
                    'warmth_score': entry.get('warmth_score', 50),
                    'message': entry.get('message', ''),
                    'timestamp': entry.get('created_at', datetime.now().isoformat())
                })
            
            return entries
        return []
    except Exception as e:
        print(f"Error getting user entries: {e}")
        return []

def save_mood_entry(user_id: str, entry: Dict, supabase: Client):
    """Save a mood entry to Supabase"""
    try:
        # Prepare entry for database (Supabase handles JSONB automatically)
        db_entry = {
            'user_id': user_id,
            'user_text': entry.get('user_text', ''),
            'sentiment': entry.get('sentiment', 'neutral'),
            'keywords': entry.get('keywords', []),  # Supabase handles JSON automatically
            'warmth_score': entry.get('warmth_score', 50),
            'message': entry.get('message', ''),
            'created_at': entry.get('timestamp', datetime.now().isoformat())
        }
        
        result = supabase.table('mood_entries').insert(db_entry).execute()
        return result.data[0] if result.data else None
    except Exception as e:
        print(f"Error saving mood entry: {e}")
        raise

def migrate_guest_data(user_id: str, guest_entries: List[Dict], supabase: Client, gamification_funcs: Dict):
    """Migrate guest session data to user account
    
    Args:
        user_id: User ID to migrate data to
        guest_entries: List of guest mood entries
        supabase: Supabase client
        gamification_funcs: Dict with functions: calculate_streak, calculate_xp, get_level_from_xp, check_badges
    """
    try:
        # Save all guest entries
        for entry in guest_entries:
            save_mood_entry(user_id, entry, supabase)
        
        # Calculate stats from entries using provided functions
        calculate_streak = gamification_funcs.get('calculate_streak')
        calculate_xp = gamification_funcs.get('calculate_xp')
        get_level_from_xp = gamification_funcs.get('get_level_from_xp')
        check_badges = gamification_funcs.get('check_badges')
        
        if not all([calculate_streak, calculate_xp, get_level_from_xp, check_badges]):
            # If functions not provided, use simple calculation
            total_entries = len(guest_entries)
            total_xp = total_entries * 15  # Approximate
            level = 1
            current_streak = 0
            best_streak = 0
            badges = []
        else:
            # Recalculate stats
            total_entries = len(guest_entries)
            current_streak, best_streak = calculate_streak(guest_entries)
            
            # Calculate total XP
            total_xp = 0
            for entry in guest_entries:
                total_xp += calculate_xp(entry, False)
            
            level = get_level_from_xp(total_xp)
            
            # Check badges
            temp_stats = {
                'current_streak': current_streak,
                'level': level
            }
            badges = check_badges(temp_stats, guest_entries)
        
        # Update user stats
        stats = {
            'total_xp': total_xp,
            'level': level,
            'current_streak': current_streak,
            'best_streak': best_streak,
            'badges': badges,
            'challenges': {},
            'completed_challenges': [],
            'milestones': [],
            'total_entries': total_entries,
            'last_entry_date': guest_entries[-1].get('timestamp') if guest_entries else None
        }
        
        update_user_stats(user_id, stats, supabase)
    except Exception as e:
        print(f"Error migrating guest data: {e}")

def get_user_last_entries(user_id: str, supabase: Client, limit: int = 10) -> List[Dict]:
    """Get last N entries for context"""
    return get_user_entries(user_id, supabase, limit=limit)

