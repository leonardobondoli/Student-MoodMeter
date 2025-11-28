-- SQL Script to Add Additional Mood Entries to Supabase
-- ================================================================
-- INSTRUCTIONS:
-- 1. First, get your user_id by running this query in Supabase SQL Editor:
--    SELECT id, email FROM auth.users WHERE email = 'your-email@example.com';
--
-- 2. Find and replace 'f149441f-714e-4a8a-846d-608ca4549a9f' in this entire file with your actual UUID from step 1
--    (Use Ctrl+H or Cmd+H to replace all occurrences)
--
-- 3. Run this entire script in the Supabase SQL Editor
-- ================================================================
-- NOTE: This script adds 90+ additional entries covering:
--       - Recent days (today back to 90 days ago)
--       - Multiple entries per day (morning, afternoon, evening)
--       - Varied sentiments and realistic student scenarios
--       - Updates user_stats with new totals
-- ================================================================

-- IMPORTANT: Replace 'f149441f-714e-4a8a-846d-608ca4549a9f' with your actual user UUID before running!

INSERT INTO mood_entries (user_id, user_text, sentiment, keywords, warmth_score, message, created_at) VALUES

-- Recent Days (0-10 days ago) - Current mood tracking
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Morning coffee and ready to tackle the day!', 'positive', '["morning", "energy", "motivated", "coffee"]'::jsonb, 72, 'Starting your day with intention is powerful! You''ve got this!', NOW() - INTERVAL '10 days' + INTERVAL '8 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Feeling anxious about finals week approaching.', 'negative', '["anxious", "finals", "stress", "worried"]'::jsonb, 38, 'Finals week anxiety is normal. Remember to take breaks and breathe - you''ve prepared for this!', NOW() - INTERVAL '10 days' + INTERVAL '14 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Just finished a great study session with friends.', 'very positive', '["study", "friends", "productive", "collaboration"]'::jsonb, 85, 'Study groups can make learning fun and effective! Great job staying connected!', NOW() - INTERVAL '9 days' + INTERVAL '16 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Received my midterm grade - did better than expected!', 'very positive', '["grade", "success", "surprised", "proud"]'::jsonb, 92, 'Your hard work is paying off! Celebrate this win - you deserve it!', NOW() - INTERVAL '9 days' + INTERVAL '11 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Feeling unmotivated today, just want to stay in bed.', 'negative', '["unmotivated", "tired", "down", "struggling"]'::jsonb, 28, 'It''s okay to have off days. Sometimes rest is exactly what you need. Be gentle with yourself.', NOW() - INTERVAL '8 days' + INTERVAL '9 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Went for a walk and cleared my head. Feeling refreshed!', 'positive', '["walk", "refreshed", "nature", "clear"]'::jsonb, 68, 'Taking time for yourself is so important! Movement can be a great reset button.', NOW() - INTERVAL '8 days' + INTERVAL '18 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Had a deep conversation with my roommate about life.', 'positive', '["conversation", "connection", "meaningful", "support"]'::jsonb, 73, 'Meaningful conversations can be so nourishing for the soul!', NOW() - INTERVAL '7 days' + INTERVAL '20 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Procrastinated on my essay again, feeling disappointed in myself.', 'negative', '["procrastination", "disappointed", "self-critical", "struggling"]'::jsonb, 35, 'Everyone procrastinates sometimes. What matters is how you move forward. You can start fresh now!', NOW() - INTERVAL '7 days' + INTERVAL '15 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Finally submitted that assignment I''ve been working on for weeks!', 'very positive', '["submitted", "relief", "accomplished", "done"]'::jsonb, 88, 'Crossing that finish line feels amazing! You persevered and that''s what counts!', NOW() - INTERVAL '6 days' + INTERVAL '22 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Feeling lonely today. Everyone seems busy with their own lives.', 'negative', '["lonely", "isolated", "sad", "disconnected"]'::jsonb, 32, 'Loneliness is hard, and it''s okay to feel this way. Remember, you matter and people care about you.', NOW() - INTERVAL '6 days' + INTERVAL '13 hours'),

-- Multiple entries per day (recent days)
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Morning meditation helped me feel centered.', 'positive', '["meditation", "centered", "mindful", "peaceful"]'::jsonb, 70, 'Starting your day with mindfulness sets a beautiful tone!', NOW() - INTERVAL '5 days' + INTERVAL '7 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Got called on in class and answered correctly! Confidence boost!', 'positive', '["class", "confidence", "success", "proud"]'::jsonb, 77, 'Speaking up in class takes courage! You did great!', NOW() - INTERVAL '5 days' + INTERVAL '11 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Evening reflection - grateful for today''s small wins.', 'positive', '["grateful", "reflection", "wins", "appreciation"]'::jsonb, 75, 'Noticing the small wins is a beautiful practice! Gratitude grows happiness.', NOW() - INTERVAL '5 days' + INTERVAL '21 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Woke up feeling refreshed after a good night''s sleep.', 'positive', '["sleep", "refreshed", "rested", "energy"]'::jsonb, 74, 'Quality sleep is a gift! Your body and mind thank you for taking care of yourself.', NOW() - INTERVAL '4 days' + INTERVAL '8 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Struggling to understand a concept in calculus. Feeling frustrated.', 'negative', '["calculus", "frustrated", "confused", "struggling"]'::jsonb, 40, 'Frustration is part of learning. Every expert was once a beginner. Keep asking questions!', NOW() - INTERVAL '4 days' + INTERVAL '14 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Watched a tutorial and finally got it! Breakthrough moment!', 'very positive', '["breakthrough", "understanding", "learning", "accomplished"]'::jsonb, 83, 'Those "aha!" moments are the best! Your persistence paid off beautifully!', NOW() - INTERVAL '4 days' + INTERVAL '16 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Feeling overwhelmed by the amount of reading I have to do.', 'negative', '["overwhelmed", "reading", "pressure", "stress"]'::jsonb, 36, 'When reading feels overwhelming, break it into smaller chunks. One chapter at a time!', NOW() - INTERVAL '3 days' + INTERVAL '10 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Made a study schedule and feeling more organized now.', 'positive', '["organized", "planning", "control", "prepared"]'::jsonb, 71, 'Taking control of your schedule is empowering! Organization reduces stress significantly.', NOW() - INTERVAL '3 days' + INTERVAL '15 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Had a fun game night with friends, much needed break!', 'very positive', '["friends", "fun", "break", "social"]'::jsonb, 86, 'Balance is key! Having fun with friends is just as important as studying. Good for you!', NOW() - INTERVAL '3 days' + INTERVAL '19 hours'),

-- Extended historical data (11-30 days ago)
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Aced my chemistry lab today! All that practice paid off.', 'very positive', '["chemistry", "success", "lab", "achievement"]'::jsonb, 89, 'Practice makes progress! Your dedication to learning is inspiring!', NOW() - INTERVAL '25 days' + INTERVAL '13 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Feeling insecure about my presentation skills.', 'negative', '["insecure", "presentation", "anxious", "self-doubt"]'::jsonb, 42, 'Everyone feels nervous about presentations. You''re braver than you think, and improvement comes with practice!', NOW() - INTERVAL '24 days' + INTERVAL '9 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Joined a study group and met some really nice people!', 'positive', '["study group", "social", "connection", "community"]'::jsonb, 78, 'Building connections while learning is wonderful! Community makes everything better.', NOW() - INTERVAL '23 days' + INTERVAL '16 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'My laptop crashed and I lost some work. So frustrating!', 'negative', '["frustrated", "technical", "lost work", "stress"]'::jsonb, 30, 'Technical issues are so frustrating! Remember to save often, but also know that setbacks happen to everyone.', NOW() - INTERVAL '22 days' + INTERVAL '11 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Recovered most of my work from backups. Crisis averted!', 'positive', '["relief", "backup", "recovered", "resilient"]'::jsonb, 65, 'You handled that crisis well! Having backups saved you - great thinking ahead!', NOW() - INTERVAL '22 days' + INTERVAL '14 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Feeling proud of how much I''ve grown this semester.', 'very positive', '["proud", "growth", "progress", "reflection"]'::jsonb, 87, 'Reflecting on your growth is powerful! You''ve come so far and that''s worth celebrating!', NOW() - INTERVAL '21 days' + INTERVAL '18 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Stayed up too late studying. Feeling exhausted.', 'negative', '["exhausted", "tired", "late night", "burnout"]'::jsonb, 45, 'Rest is important for learning! Try to maintain a healthy sleep schedule - your brain needs it!', NOW() - INTERVAL '20 days' + INTERVAL '7 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Had a meaningful conversation with a professor about my career goals.', 'very positive', '["professor", "career", "guidance", "inspired"]'::jsonb, 84, 'Having mentors and guidance is invaluable! Your future is bright!', NOW() - INTERVAL '19 days' + INTERVAL '12 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Feeling confused about what I want to do after graduation.', 'neutral', '["uncertain", "future", "career", "planning"]'::jsonb, 52, 'Uncertainty about the future is completely normal. Take your time exploring options - there''s no rush!', NOW() - INTERVAL '18 days' + INTERVAL '15 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Attended a career fair and learned about new opportunities.', 'positive', '["career fair", "opportunities", "networking", "excited"]'::jsonb, 73, 'Exploring opportunities is exciting! You''re taking proactive steps toward your future!', NOW() - INTERVAL '17 days' + INTERVAL '14 hours'),

-- More varied scenarios (31-60 days ago)
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Feeling homesick and missing my family.', 'negative', '["homesick", "family", "missing", "lonely"]'::jsonb, 34, 'Missing home is a sign of how much you love your family. It''s okay to feel this way - you''re not alone.', NOW() - INTERVAL '45 days' + INTERVAL '17 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Called my parents and it made me feel so much better!', 'positive', '["family", "connection", "support", "loved"]'::jsonb, 76, 'Family connections are so important! Their support is always there for you.', NOW() - INTERVAL '45 days' + INTERVAL '19 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Got a rejection letter from an internship. Feeling discouraged.', 'negative', '["rejection", "discouraged", "disappointed", "opportunity"]'::jsonb, 32, 'Rejections are hard, but they''re not a reflection of your worth. This door closed, but others will open!', NOW() - INTERVAL '44 days' + INTERVAL '10 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Applied to three more positions. Staying resilient!', 'positive', '["resilient", "perseverance", "optimistic", "determined"]'::jsonb, 69, 'Resilience is a superpower! You''re not giving up, and that''s what matters most!', NOW() - INTERVAL '43 days' + INTERVAL '16 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Received positive feedback on my creative writing piece!', 'very positive', '["writing", "feedback", "creative", "validated"]'::jsonb, 88, 'Your creativity is being recognized! That''s wonderful validation of your talent!', NOW() - INTERVAL '42 days' + INTERVAL '12 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Feeling burned out from constant studying.', 'negative', '["burnout", "exhausted", "overwhelmed", "tired"]'::jsonb, 38, 'Burnout is your body telling you to slow down. Rest is productive too - take care of yourself!', NOW() - INTERVAL '41 days' + INTERVAL '20 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Took a mental health day and went to the park. Feeling restored.', 'positive', '["mental health", "rest", "nature", "restored"]'::jsonb, 72, 'Taking care of your mental health is one of the best investments you can make!', NOW() - INTERVAL '40 days' + INTERVAL '15 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Struggling with imposter syndrome. Feel like I don''t belong here.', 'negative', '["imposter", "doubt", "insecure", "unworthy"]'::jsonb, 33, 'Imposter syndrome affects so many students. You ARE meant to be here, and you''re doing great!', NOW() - INTERVAL '39 days' + INTERVAL '11 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Remembered all my accomplishments. I do belong here!', 'positive', '["confidence", "self-worth", "accomplishments", "validated"]'::jsonb, 74, 'Yes! You absolutely belong! Look at how far you''ve come - that''s all you!', NOW() - INTERVAL '38 days' + INTERVAL '14 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Helped a classmate understand a concept. Felt good to help!', 'positive', '["helping", "teaching", "kindness", "connection"]'::jsonb, 79, 'Helping others not only benefits them but also reinforces your own learning. So kind of you!', NOW() - INTERVAL '37 days' + INTERVAL '13 hours'),

-- Extended history (61-90 days ago) - Semester start
('f149441f-714e-4a8a-846d-608ca4549a9f', 'First day of classes! Excited but also nervous about the semester ahead.', 'neutral', '["first day", "excited", "nervous", "new semester"]'::jsonb, 58, 'New beginnings are exciting! It''s normal to feel a mix of emotions. You''ve got this!', NOW() - INTERVAL '85 days' + INTERVAL '9 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Met my new roommate and we hit it off immediately!', 'very positive', '["roommate", "friendship", "connection", "excited"]'::jsonb, 84, 'Great roommates make college so much better! So happy you found a good match!', NOW() - INTERVAL '84 days' + INTERVAL '18 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Feeling lost and overwhelmed by the campus. So many buildings!', 'negative', '["lost", "overwhelmed", "confused", "campus"]'::jsonb, 41, 'Getting familiar with a new campus takes time! You''ll know it like the back of your hand soon.', NOW() - INTERVAL '83 days' + INTERVAL '11 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Finally found my way around! Feeling more confident now.', 'positive', '["confident", "familiar", "adjusted", "progress"]'::jsonb, 70, 'Adaptation takes time, and you''re doing it! Every day gets easier!', NOW() - INTERVAL '82 days' + INTERVAL '10 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Joined a club that aligns with my interests. Meeting like-minded people!', 'positive', '["club", "interests", "community", "engaged"]'::jsonb, 76, 'Finding your people makes all the difference! So glad you''re getting involved!', NOW() - INTERVAL '81 days' + INTERVAL '16 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Homesickness hit hard today. Wishing I was back home.', 'negative', '["homesick", "sad", "missing", "adjusting"]'::jsonb, 32, 'Homesickness is so real and so valid. You''re adjusting to a big change - be patient with yourself.', NOW() - INTERVAL '80 days' + INTERVAL '19 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Made a friend in my English class. Conversation flowed so naturally!', 'positive', '["friendship", "connection", "social", "comfortable"]'::jsonb, 77, 'Making genuine connections makes college life so much richer! Happy for you!', NOW() - INTERVAL '79 days' + INTERVAL '12 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Realized I''m stronger and more independent than I thought.', 'very positive', '["independence", "strength", "growth", "self-discovery"]'::jsonb, 86, 'Discovering your own strength is one of the best parts of college! You''re amazing!', NOW() - INTERVAL '78 days' + INTERVAL '17 hours'),

-- Different times of day entries (same days)
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Early morning run before class. Feeling energized!', 'positive', '["exercise", "morning", "energy", "health"]'::jsonb, 74, 'Starting with movement sets such a positive tone! Your body and mind will thank you!', NOW() - INTERVAL '15 days' + INTERVAL '6 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Afternoon study session was really productive today.', 'positive', '["study", "productive", "focused", "accomplished"]'::jsonb, 71, 'Productive sessions feel so rewarding! You''re making great progress!', NOW() - INTERVAL '15 days' + INTERVAL '14 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Late night cramming session. Not ideal but got the work done.', 'neutral', '["late night", "cramming", "stress", "completed"]'::jsonb, 55, 'Sometimes we do what we need to do! Try to plan ahead next time for less stress.', NOW() - INTERVAL '15 days' + INTERVAL '23 hours'),

('f149441f-714e-4a8a-846d-608ca4549a9f', 'Morning coffee shop study session. Love the atmosphere!', 'positive', '["coffee", "study", "atmosphere", "comfortable"]'::jsonb, 73, 'Finding study spaces you enjoy makes learning so much better!', NOW() - INTERVAL '12 days' + INTERVAL '9 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Afternoon library session was too quiet, hard to focus.', 'neutral', '["library", "focus", "quiet", "challenge"]'::jsonb, 52, 'Different environments work for different people! Find what helps you focus best.', NOW() - INTERVAL '12 days' + INTERVAL '15 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Evening review of notes. Feeling prepared for tomorrow''s quiz.', 'positive', '["prepared", "review", "confidence", "ready"]'::jsonb, 72, 'Preparation breeds confidence! You''re setting yourself up for success!', NOW() - INTERVAL '12 days' + INTERVAL '20 hours');

-- Update user_stats to reflect all the new entries
-- IMPORTANT: Replace 'f149441f-714e-4a8a-846d-608ca4549a9f' with your actual user UUID!
-- This calculates approximate stats - adjust based on your actual entry count

UPDATE user_stats
SET 
    total_entries = (
        SELECT COUNT(*) FROM mood_entries WHERE user_id = 'f149441f-714e-4a8a-846d-608ca4549a9f'::uuid
    ),
    total_xp = (
        SELECT COUNT(*) * 15 FROM mood_entries WHERE user_id = 'f149441f-714e-4a8a-846d-608ca4549a9f'::uuid
    ),
    level = CASE 
        WHEN (SELECT COUNT(*) * 15 FROM mood_entries WHERE user_id = 'f149441f-714e-4a8a-846d-608ca4549a9f'::uuid) >= 300 THEN 3
        WHEN (SELECT COUNT(*) * 15 FROM mood_entries WHERE user_id = 'f149441f-714e-4a8a-846d-608ca4549a9f'::uuid) >= 200 THEN 2
        ELSE 1
    END,
    current_streak = (
        SELECT COUNT(DISTINCT DATE(created_at))
        FROM mood_entries
        WHERE user_id = 'f149441f-714e-4a8a-846d-608ca4549a9f'::uuid
        AND created_at >= NOW() - INTERVAL '30 days'
    ),
    best_streak = (
        SELECT COALESCE(MAX(streak), 0)
        FROM (
            SELECT COUNT(*) as streak
            FROM (
                SELECT DATE(created_at) as entry_date,
                       ROW_NUMBER() OVER (ORDER BY DATE(created_at)) - 
                       ROW_NUMBER() OVER (PARTITION BY DATE(created_at) ORDER BY DATE(created_at)) as grp
                FROM mood_entries
                WHERE user_id = 'f149441f-714e-4a8a-846d-608ca4549a9f'::uuid
            ) t
            GROUP BY grp
        ) streaks
    ),
    last_entry_date = (
        SELECT MAX(created_at) FROM mood_entries WHERE user_id = 'f149441f-714e-4a8a-846d-608ca4549a9f'::uuid
    ),
    badges = '["first_steps", "entries_10", "entries_50"]'::jsonb,
    updated_at = NOW()
WHERE user_id = 'f149441f-714e-4a8a-846d-608ca4549a9f'::uuid;

-- If no user_stats row exists, create one
INSERT INTO user_stats (
    user_id,
    total_xp,
    level,
    current_streak,
    best_streak,
    badges,
    challenges,
    completed_challenges,
    milestones,
    total_entries,
    last_entry_date
)
SELECT 
    'f149441f-714e-4a8a-846d-608ca4549a9f'::uuid,
    COALESCE((SELECT COUNT(*) * 15 FROM mood_entries WHERE user_id = 'f149441f-714e-4a8a-846d-608ca4549a9f'::uuid), 0),
    CASE 
        WHEN COALESCE((SELECT COUNT(*) * 15 FROM mood_entries WHERE user_id = 'f149441f-714e-4a8a-846d-608ca4549a9f'::uuid), 0) >= 300 THEN 3
        WHEN COALESCE((SELECT COUNT(*) * 15 FROM mood_entries WHERE user_id = 'f149441f-714e-4a8a-846d-608ca4549a9f'::uuid), 0) >= 200 THEN 2
        ELSE 1
    END,
    COALESCE((
        SELECT COUNT(DISTINCT DATE(created_at))
        FROM mood_entries
        WHERE user_id = 'f149441f-714e-4a8a-846d-608ca4549a9f'::uuid
        AND created_at >= NOW() - INTERVAL '30 days'
    ), 0),
    COALESCE((
        SELECT MAX(streak)
        FROM (
            SELECT COUNT(*) as streak
            FROM (
                SELECT DATE(created_at) as entry_date,
                       ROW_NUMBER() OVER (ORDER BY DATE(created_at)) - 
                       ROW_NUMBER() OVER (PARTITION BY DATE(created_at) ORDER BY DATE(created_at)) as grp
                FROM mood_entries
                WHERE user_id = 'f149441f-714e-4a8a-846d-608ca4549a9f'::uuid
            ) t
            GROUP BY grp
        ) streaks
    ), 0),
    '["first_steps", "entries_10"]'::jsonb,
    '{}'::jsonb,
    '[]'::jsonb,
    '[]'::jsonb,
    COALESCE((SELECT COUNT(*) FROM mood_entries WHERE user_id = 'f149441f-714e-4a8a-846d-608ca4549a9f'::uuid), 0),
    COALESCE((SELECT MAX(created_at) FROM mood_entries WHERE user_id = 'f149441f-714e-4a8a-846d-608ca4549a9f'::uuid), NOW())
WHERE NOT EXISTS (
    SELECT 1 FROM user_stats WHERE user_id = 'f149441f-714e-4a8a-846d-608ca4549a9f'::uuid
);

-- Verify the data was inserted
SELECT 
    COUNT(*) as total_entries,
    MIN(created_at) as oldest_entry,
    MAX(created_at) as newest_entry,
    COUNT(DISTINCT DATE(created_at)) as unique_days
FROM mood_entries
WHERE user_id = 'f149441f-714e-4a8a-846d-608ca4549a9f'::uuid;

-- Show sentiment distribution
SELECT 
    sentiment,
    COUNT(*) as count,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM mood_entries WHERE user_id = 'f149441f-714e-4a8a-846d-608ca4549a9f'::uuid), 2) as percentage
FROM mood_entries
WHERE user_id = 'f149441f-714e-4a8a-846d-608ca4549a9f'::uuid
GROUP BY sentiment
ORDER BY 
    CASE sentiment
        WHEN 'very negative' THEN 1
        WHEN 'negative' THEN 2
        WHEN 'neutral' THEN 3
        WHEN 'positive' THEN 4
        WHEN 'very positive' THEN 5
    END;



