-- SQL Script to Populate Supabase with Historical Mood Entries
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

-- Set your user_id here (replace 'f149441f-714e-4a8a-846d-608ca4549a9f' with your actual UUID)
-- Example: '123e4567-e89b-12d3-a456-426614174000'

-- Insert historical mood entries (going back 60 days)
-- Each entry will have a different date to test the timeline features

-- IMPORTANT: Replace 'f149441f-714e-4a8a-846d-608ca4549a9f' with your actual user UUID before running!

INSERT INTO mood_entries (user_id, user_text, sentiment, keywords, warmth_score, message, created_at) VALUES

-- Week 1 (60-53 days ago) - Various moods
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Feeling great about my studies today!', 'positive', '["happy", "studies", "motivated"]'::jsonb, 75, 'That''s wonderful! Keep up the great work with your studies!', NOW() - INTERVAL '60 days' + INTERVAL '2 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Had a tough exam today, feeling stressed.', 'negative', '["exam", "stressed", "worried"]'::jsonb, 35, 'It''s completely understandable to feel stressed after an exam. Take some time to relax and breathe.', NOW() - INTERVAL '59 days' + INTERVAL '10 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Just a normal day, nothing special.', 'neutral', '["normal", "routine", "average"]'::jsonb, 50, 'Every day is part of your journey. Sometimes normal days are just as important!', NOW() - INTERVAL '58 days' + INTERVAL '15 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Amazing day! Got my assignment graded and did well!', 'very positive', '["success", "achievement", "proud"]'::jsonb, 90, 'Congratulations on your achievement! You should be proud of yourself!', NOW() - INTERVAL '57 days' + INTERVAL '11 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Feeling a bit down today, not sure why.', 'negative', '["sad", "down", "uncertain"]'::jsonb, 40, 'It''s okay to have down days. Remember, feelings are temporary and tomorrow can be better.', NOW() - INTERVAL '56 days' + INTERVAL '14 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Working on a group project, excited about it!', 'positive', '["collaboration", "excited", "project"]'::jsonb, 70, 'Group projects can be really rewarding! Hope it goes well!', NOW() - INTERVAL '55 days' + INTERVAL '9 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Feeling overwhelmed with all the work I have to do.', 'negative', '["overwhelmed", "work", "pressure"]'::jsonb, 30, 'It''s okay to feel overwhelmed sometimes. Break things down into smaller tasks and take it one step at a time.', NOW() - INTERVAL '54 days' + INTERVAL '16 hours'),

-- Week 2 (52-45 days ago) - Building a streak
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Started my morning with a good workout!', 'positive', '["exercise", "health", "energy"]'::jsonb, 72, 'Great way to start the day! Exercise can really boost your mood!', NOW() - INTERVAL '52 days' + INTERVAL '7 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Met a friend for coffee, had a nice chat.', 'positive', '["friends", "social", "relaxed"]'::jsonb, 68, 'Social connections are so important! Glad you had a nice time!', NOW() - INTERVAL '51 days' + INTERVAL '14 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Finished reading a chapter for class.', 'neutral', '["reading", "study", "academic"]'::jsonb, 55, 'Every chapter you read brings you closer to your goals!', NOW() - INTERVAL '50 days' + INTERVAL '19 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Got feedback on my essay, it was really positive!', 'very positive', '["feedback", "success", "validation"]'::jsonb, 88, 'Receiving positive feedback must feel amazing! Your hard work is paying off!', NOW() - INTERVAL '49 days' + INTERVAL '12 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Feeling tired but accomplished today.', 'neutral', '["tired", "accomplished", "content"]'::jsonb, 52, 'The feeling of accomplishment is worth the tiredness! Rest well!', NOW() - INTERVAL '48 days' + INTERVAL '20 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Had a presentation today, I think it went well!', 'positive', '["presentation", "confidence", "relief"]'::jsonb, 73, 'Presentations can be nerve-wracking, but you did it! Well done!', NOW() - INTERVAL '47 days' + INTERVAL '13 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Just completed all my homework for the week!', 'very positive', '["homework", "completed", "relieved"]'::jsonb, 85, 'Completing all your homework is a huge accomplishment! Enjoy your weekend!', NOW() - INTERVAL '46 days' + INTERVAL '18 hours'),

-- Week 3 (44-37 days ago) - Mixed feelings
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Feeling uncertain about my future plans.', 'neutral', '["uncertain", "future", "planning"]'::jsonb, 48, 'It''s normal to feel uncertain about the future. Take it one day at a time.', NOW() - INTERVAL '44 days' + INTERVAL '11 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Had a disagreement with a classmate, feeling frustrated.', 'negative', '["conflict", "frustrated", "disagreement"]'::jsonb, 38, 'Disagreements happen, but they don''t define your day. Give yourself time to process.', NOW() - INTERVAL '43 days' + INTERVAL '15 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Discovered a new study technique that works for me!', 'positive', '["learning", "growth", "discovery"]'::jsonb, 74, 'Finding what works for you is a great discovery! Keep exploring!', NOW() - INTERVAL '42 days' + INTERVAL '10 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Feeling really homesick today.', 'negative', '["homesick", "lonely", "missing"]'::jsonb, 32, 'Homesickness is completely normal. It shows how much you care about home.', NOW() - INTERVAL '41 days' + INTERVAL '17 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Joined a new club on campus, excited to meet new people!', 'very positive', '["new", "club", "excited"]'::jsonb, 82, 'Stepping out of your comfort zone is amazing! Hope you meet great people!', NOW() - INTERVAL '40 days' + INTERVAL '16 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Feeling a bit under the weather.', 'negative', '["sick", "tired", "unwell"]'::jsonb, 42, 'Take care of yourself! Rest and recovery are important. Feel better soon!', NOW() - INTERVAL '39 days' + INTERVAL '9 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Did well on a quiz I was worried about!', 'positive', '["quiz", "success", "relief"]'::jsonb, 76, 'All that worry and you did great! Trust yourself more next time!', NOW() - INTERVAL '38 days' + INTERVAL '14 hours'),

-- Week 4 (36-29 days ago) - Positive trend
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Had an amazing conversation with my professor about my project.', 'very positive', '["professor", "academic", "inspired"]'::jsonb, 87, 'Meaningful conversations with professors can be so inspiring!', NOW() - INTERVAL '36 days' + INTERVAL '11 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Organized my study schedule for the month, feeling prepared!', 'positive', '["organized", "prepared", "planning"]'::jsonb, 71, 'Being organized is a superpower! You''re setting yourself up for success!', NOW() - INTERVAL '35 days' + INTERVAL '8 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Feeling grateful for the support I have from friends and family.', 'very positive', '["grateful", "support", "loved"]'::jsonb, 92, 'Gratitude is beautiful! Having a support system is wonderful.', NOW() - INTERVAL '34 days' + INTERVAL '19 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Struggling with a difficult concept in class.', 'negative', '["difficult", "struggling", "confused"]'::jsonb, 36, 'Struggling means you''re learning! Keep asking questions and don''t give up.', NOW() - INTERVAL '33 days' + INTERVAL '13 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Finally understood that concept after studying more!', 'positive', '["breakthrough", "understanding", "learning"]'::jsonb, 78, 'Breakthrough moments are the best! Your persistence paid off!', NOW() - INTERVAL '32 days' + INTERVAL '16 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Feeling balanced today, good mix of work and rest.', 'neutral', '["balanced", "rest", "work"]'::jsonb, 58, 'Balance is key to a healthy life! Great job maintaining it!', NOW() - INTERVAL '31 days' + INTERVAL '12 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Attended an interesting workshop today!', 'positive', '["workshop", "learning", "engaged"]'::jsonb, 69, 'Continuous learning is awesome! Hope you learned something valuable!', NOW() - INTERVAL '30 days' + INTERVAL '15 hours'),

-- Week 5 (28-21 days ago) - Continuing progress
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Feeling proud of my progress this semester!', 'very positive', '["proud", "progress", "achievement"]'::jsonb, 89, 'You should be proud! Progress, no matter how small, is still progress!', NOW() - INTERVAL '28 days' + INTERVAL '10 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Had a tough day but handled it well.', 'neutral', '["resilient", "challenging", "coping"]'::jsonb, 54, 'Handling tough days with grace shows your strength and resilience!', NOW() - INTERVAL '27 days' + INTERVAL '18 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Started a new hobby, really enjoying it!', 'positive', '["hobby", "enjoyment", "creativity"]'::jsonb, 77, 'Having hobbies is so important for balance! What are you doing?', NOW() - INTERVAL '26 days' + INTERVAL '14 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Feeling anxious about upcoming deadlines.', 'negative', '["anxious", "deadlines", "pressure"]'::jsonb, 34, 'Anxiety about deadlines is normal. Make a plan and tackle them one by one.', NOW() - INTERVAL '25 days' + INTERVAL '11 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Finished one of my big assignments early!', 'very positive', '["accomplishment", "ahead", "relieved"]'::jsonb, 86, 'Finishing early is amazing! Now you have time for other things!', NOW() - INTERVAL '24 days' + INTERVAL '16 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Had a relaxing weekend, feeling refreshed.', 'positive', '["rest", "weekend", "refreshed"]'::jsonb, 72, 'Rest is just as important as work! Glad you took time to refresh!', NOW() - INTERVAL '23 days' + INTERVAL '20 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Feeling motivated to start the new week strong!', 'positive', '["motivated", "fresh", "ready"]'::jsonb, 75, 'Starting the week with motivation sets a great tone! You''ve got this!', NOW() - INTERVAL '22 days' + INTERVAL '8 hours'),

-- Week 6 (20-13 days ago) - Recent history
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Learned something new about myself today.', 'positive', '["self-discovery", "growth", "awareness"]'::jsonb, 70, 'Self-discovery is a beautiful journey! Keep learning about yourself!', NOW() - INTERVAL '20 days' + INTERVAL '13 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Feeling a bit lonely today, missing social connection.', 'negative', '["lonely", "isolation", "social"]'::jsonb, 37, 'Loneliness is hard. Remember, there are people who care about you.', NOW() - INTERVAL '19 days' + INTERVAL '17 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Had a study session with friends, it was productive!', 'positive', '["friends", "study", "productive"]'::jsonb, 73, 'Study sessions with friends can be both fun and productive!', NOW() - INTERVAL '18 days' + INTERVAL '15 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Received a compliment from my teacher today!', 'very positive', '["compliment", "validation", "appreciated"]'::jsonb, 84, 'Receiving recognition for your work feels great! You deserve it!', NOW() - INTERVAL '17 days' + INTERVAL '12 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Feeling overwhelmed but taking it one step at a time.', 'neutral', '["overwhelmed", "coping", "resilient"]'::jsonb, 51, 'Taking things one step at a time is the right approach! You''re doing great!', NOW() - INTERVAL '16 days' + INTERVAL '14 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Celebrated a small win today!', 'positive', '["celebration", "achievement", "happy"]'::jsonb, 79, 'Small wins deserve celebration too! Every achievement matters!', NOW() - INTERVAL '15 days' + INTERVAL '18 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Feeling inspired after watching a documentary.', 'positive', '["inspired", "learning", "curiosity"]'::jsonb, 74, 'Inspiration can come from anywhere! What did you watch?', NOW() - INTERVAL '14 days' + INTERVAL '19 hours'),

-- Week 7 (12-5 days ago) - Most recent
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Had a productive study day, feeling accomplished!', 'positive', '["productive", "accomplished", "satisfied"]'::jsonb, 76, 'Productive days feel so good! You should be proud of yourself!', NOW() - INTERVAL '12 days' + INTERVAL '16 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Feeling uncertain but trying to stay positive.', 'neutral', '["uncertain", "optimistic", "hope"]'::jsonb, 56, 'Staying positive during uncertain times shows your strength!', NOW() - INTERVAL '11 days' + INTERVAL '10 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Had an amazing day! Everything just clicked!', 'very positive', '["amazing", "perfect", "grateful"]'::jsonb, 93, 'Those perfect days are magical! So happy you experienced one!', NOW() - INTERVAL '10 days' + INTERVAL '14 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Feeling tired but determined to keep going.', 'neutral', '["tired", "determined", "perseverance"]'::jsonb, 53, 'Determination in the face of tiredness is admirable! Rest when you need to!', NOW() - INTERVAL '9 days' + INTERVAL '17 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Made progress on my long-term goals today!', 'very positive', '["progress", "goals", "future"]'::jsonb, 81, 'Working toward long-term goals is impressive! Keep moving forward!', NOW() - INTERVAL '8 days' + INTERVAL '11 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Feeling a mix of emotions today, it''s been a rollercoaster.', 'neutral', '["mixed", "complex", "emotional"]'::jsonb, 52, 'Emotions can be complex and that''s perfectly okay! Feel what you feel.', NOW() - INTERVAL '7 days' + INTERVAL '15 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Had a great conversation with a mentor today!', 'positive', '["mentor", "guidance", "inspired"]'::jsonb, 78, 'Mentors can provide such valuable perspectives! Glad you had that conversation!', NOW() - INTERVAL '6 days' + INTERVAL '13 hours'),

-- Last few days (4-1 days ago) - Very recent
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Feeling grateful for the opportunities I have.', 'very positive', '["grateful", "opportunities", "blessed"]'::jsonb, 88, 'Gratitude is a powerful emotion! It''s great you recognize your opportunities!', NOW() - INTERVAL '4 days' + INTERVAL '12 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Had some setbacks but learned from them.', 'neutral', '["setback", "learning", "growth"]'::jsonb, 57, 'Learning from setbacks is a sign of maturity and growth!', NOW() - INTERVAL '3 days' + INTERVAL '16 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Feeling excited about upcoming projects!', 'positive', '["excited", "projects", "anticipation"]'::jsonb, 75, 'Anticipation and excitement can be great motivators! Hope your projects go well!', NOW() - INTERVAL '2 days' + INTERVAL '10 hours'),
('f149441f-714e-4a8a-846d-608ca4549a9f', 'Reflecting on my journey and feeling proud of how far I''ve come.', 'very positive', '["reflection", "proud", "journey"]'::jsonb, 90, 'Taking time to reflect on your journey is beautiful! You''ve come so far!', NOW() - INTERVAL '1 day' + INTERVAL '14 hours');

-- Update user_stats to reflect the historical data
-- Calculate totals (approximately 60 entries)
-- IMPORTANT: Replace 'f149441f-714e-4a8a-846d-608ca4549a9f' with your actual user UUID here too!
UPDATE user_stats
SET 
    total_entries = 60,
    total_xp = 900,  -- Approximate: 60 entries * 15 XP average
    level = 3,  -- Based on total_xp calculation
    current_streak = 60,  -- Assuming consecutive entries
    best_streak = 60,
    last_entry_date = NOW() - INTERVAL '1 day' + INTERVAL '14 hours',
    badges = '["first_steps", "entries_10", "entries_50", "streak_7", "streak_14", "streak_30"]'::jsonb,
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
    900,
    3,
    60,
    60,
    '["first_steps", "entries_10", "entries_50", "streak_7", "streak_14", "streak_30"]'::jsonb,
    '{}'::jsonb,
    '[]'::jsonb,
    '[]'::jsonb,
    60,
    NOW() - INTERVAL '1 day' + INTERVAL '14 hours'
WHERE NOT EXISTS (
    SELECT 1 FROM user_stats WHERE user_id = 'f149441f-714e-4a8a-846d-608ca4549a9f'::uuid
);

-- Verify the data was inserted
SELECT 
    COUNT(*) as total_entries,
    MIN(created_at) as oldest_entry,
    MAX(created_at) as newest_entry
FROM mood_entries
WHERE user_id = 'f149441f-714e-4a8a-846d-608ca4549a9f'::uuid;

