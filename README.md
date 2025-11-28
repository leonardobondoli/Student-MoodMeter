# Student Sentiment GPT 💭

A Streamlit web application that helps students analyze their emotional well-being using OpenAI's GPT-4o-mini model, with gamification features and user authentication via Supabase!

## Features

- **User Authentication**: Secure login/register system via Supabase
- **Guest Mode**: Try the app without creating an account (session-only data)
- **Data Persistence**: All your data is securely stored in Supabase
- **Sentiment Analysis**: Analyze emotional state with AI-powered sentiment detection
- **Context-Aware Responses**: Personalized analysis based on your recent mood entries
- **Mood Tracking**: Track your emotional well-being over time with warmth scores (0-100)
- **Gamification System**:
  - **Streak System**: Track consecutive days of logging
  - **XP & Leveling**: Earn XP for each entry and level up
  - **Badges**: Unlock achievements for milestones and consistency
  - **Progress Tracking**: Visual progress bars and stats
- **Visualizations**: 
  - Mood evolution chart in sidebar with time range selector
  - Keyword cloud visualization (using your actual input words)
  - Weekly summary with sentiment distribution and average warmth scores
- **Quick Dashboard**: View your last mood, top keywords, average score, and gamification stats
- **Data Persistence**: All entries saved to `mood_history.json` and stats to `user_stats.json`

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Set Up Supabase

1. **Create a Supabase Project:**
   - Go to [supabase.com](https://supabase.com) and sign up/login
   - Create a new project
   - Wait for the project to be provisioned (~2 minutes)

2. **Get Your Supabase Credentials:**
   - In your Supabase dashboard, go to **Settings → API**
   - Copy your **Project URL** (e.g., `https://xxxxx.supabase.co`)
   - Copy your **anon public** key (starts with `eyJ...`)

3. **Set Up Database Tables:**
   - Go to **SQL Editor** in your Supabase dashboard
   - Run the following SQL to create tables:

```sql
-- Mood entries table
CREATE TABLE mood_entries (
    id BIGSERIAL PRIMARY KEY,
    user_id UUID REFERENCES auth.users(id) ON DELETE CASCADE,
    user_text TEXT NOT NULL,
    sentiment TEXT NOT NULL,
    keywords JSONB,
    warmth_score INTEGER NOT NULL,
    message TEXT NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- User stats table
CREATE TABLE user_stats (
    user_id UUID PRIMARY KEY REFERENCES auth.users(id) ON DELETE CASCADE,
    total_xp INTEGER DEFAULT 0,
    level INTEGER DEFAULT 1,
    current_streak INTEGER DEFAULT 0,
    best_streak INTEGER DEFAULT 0,
    badges JSONB DEFAULT '[]'::jsonb,
    challenges JSONB DEFAULT '{}'::jsonb,
    completed_challenges JSONB DEFAULT '[]'::jsonb,
    milestones JSONB DEFAULT '[]'::jsonb,
    last_entry_date TIMESTAMP WITH TIME ZONE,
    total_entries INTEGER DEFAULT 0,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Enable Row Level Security
ALTER TABLE mood_entries ENABLE ROW LEVEL SECURITY;
ALTER TABLE user_stats ENABLE ROW LEVEL SECURITY;

-- RLS Policies: Users can only access their own data
CREATE POLICY "Users can view own entries"
    ON mood_entries FOR SELECT
    USING (auth.uid() = user_id);

CREATE POLICY "Users can insert own entries"
    ON mood_entries FOR INSERT
    WITH CHECK (auth.uid() = user_id);

CREATE POLICY "Users can view own stats"
    ON user_stats FOR SELECT
    USING (auth.uid() = user_id);

CREATE POLICY "Users can update own stats"
    ON user_stats FOR UPDATE
    USING (auth.uid() = user_id);

CREATE POLICY "Users can insert own stats"
    ON user_stats FOR INSERT
    WITH CHECK (auth.uid() = user_id);
```

4. **Configure Authentication:**
   - Go to **Authentication → Settings** in Supabase
   - Enable **Email** provider
   - (Optional) Enable **Google** or **GitHub** OAuth providers

### 3. Configure Environment Variables

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

Then edit `.env` and add your credentials:

```env
OPENAI_API_KEY=your_openai_api_key_here
SUPABASE_URL=https://your-project-id.supabase.co
SUPABASE_KEY=your_anon_public_key_here
```

### 4. Run the Application

```bash
streamlit run app.py
```

The application will open in your default web browser at `http://localhost:8501`

### 5. First Time Setup

When you first run the app:
- You'll see a login/register page
- **Register** to create an account (or use **Login** if you already have one)
- **Continue as Guest** to use the app without an account (data won't be saved permanently)

## Usage

1. **Enter your feelings**: Type how you're feeling in the text area
2. **Analyze**: Click the "Analyze Sentiment" button
3. **Earn XP**: Get points for each entry (base 10 + warmth bonus + streak bonus)
4. **Level Up**: Progress through levels as you earn XP
5. **Unlock Badges**: Earn achievements for streaks, entry counts, and milestones
6. **View results**: See your sentiment, keywords, warmth score, and a personalized message
7. **Explore views**: Use the tabs to view previous entries, keyword clouds, weekly summaries, and dashboard

## Gamification System

### XP System
- **Base XP**: 10 points per entry
- **Warmth Bonus**: Up to 10 bonus XP based on warmth score
- **Streak Bonus**: 5 bonus XP for maintaining consecutive days

### Level System
- Levels increase exponentially based on total XP
- Formula: `XP needed = 100 * (level ^ 1.5)`
- Level up celebrations with balloons animation

### Badges
- **First Steps** 👣: Made your first entry
- **Week Warrior** 🔥: 7-day streak
- **Two Week Champion** ⚡: 14-day streak
- **Monthly Master** 🌟: 30-day streak
- **Century Streak** 💯: 100-day streak
- **Getting Started** 📝: 10 total entries
- **Self-Aware** 🧠: 50 total entries
- **Mood Expert** 📊: 100 total entries
- **Sunshine Seeker** ☀️: 10 positive entries
- **Rising Star** ⭐: Reached Level 5
- **Mood Master** 👑: Reached Level 10
- **Legend** 🏆: Reached Level 20

### Streaks
- Track consecutive days of logging
- Current streak and best streak displayed in sidebar
- Streak bonuses for maintaining consistency

## Project Structure

```
├── app.py                 # Main Streamlit application
├── auth.py                # Authentication module (login, register, guest)
├── database.py            # Supabase database operations
├── config.py              # Supabase client configuration
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variable template
├── .gitignore            # Git ignore file
├── README.md             # This file
└── (old JSON files kept for backup/migration)
```

## Features Detail

### Sentiment Analysis
- Uses GPT-4o-mini for intelligent sentiment analysis
- Returns: sentiment label, keywords, warmth score (0-100), and a heart-warming message
- Context-aware: Uses your last 10 entries to personalize responses

### Data Storage
- All entries saved to Supabase `mood_entries` table
- Each entry includes: user text, sentiment, keywords, warmth score, message, and timestamp
- Gamification stats saved to Supabase `user_stats` table
- **Row Level Security (RLS)**: Users can only access their own data
- **Guest Mode**: Data stored in browser session only (not persisted)

### Visualizations
- **Sidebar Chart**: Line chart showing warmth scores over time with date range selector
- **Keyword Cloud**: Word cloud of words from your actual input text (positive or negative sentiments)
- **Weekly Summary**: Bar chart of sentiment distribution and line chart of average warmth scores
- **Quick Dashboard**: Overview of your latest mood, top keywords, average score, and gamification stats

## Error Handling

The application handles:
- Missing API key (displays helpful error message)
- API errors (shows error details)
- File errors (graceful fallback)

## Notes

- The application uses mood-based color coding for better visual feedback
- All text is displayed with proper styling for readability
- The keyword cloud uses words from your actual input text, not AI-extracted keywords
- Gamification stats persist across sessions

## License

This project is for educational purposes.

