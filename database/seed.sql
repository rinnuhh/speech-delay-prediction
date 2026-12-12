-- Dummy seed data for SpeechDelayPrediction (SproutSpeech)
USE speech_delay_db;

INSERT INTO users (id, full_name, email, password_hash, phone, role) VALUES
(1, 'Sarah Jenkins', 'parent@demo.com', 'pbkdf2:sha256:600000$demo$00000000000000000000000000000000', '+1 (555) 234-8910', 'parent')
ON DUPLICATE KEY UPDATE full_name = VALUES(full_name);

INSERT INTO children (id, parent_id, full_name, date_of_birth, age_months, gender, primary_language, known_conditions, notes) VALUES
(1, 1, 'Leo Jenkins', '2023-08-15', 39, 'male', 'English', 'Mild recurrent ear infections (resolved)', 'Very expressive with gestures; enjoys animal picture books and singing.'),
(2, 1, 'Maya Jenkins', '2024-11-10', 25, 'female', 'English', 'None reported', 'Uses 2-word phrases consistently; curious about colors and shapes.')
ON DUPLICATE KEY UPDATE full_name = VALUES(full_name);

INSERT INTO speech_recordings (id, child_id, file_name, file_path, duration_seconds, prompt_used, source_type) VALUES
(1, 1, 'leo_animal_naming.wav', '/static/uploads/leo_animal_naming.wav', 18, 'Name 5 animals on the picture card', 'microphone'),
(2, 1, 'leo_story_retell.mp3', '/static/uploads/leo_story_retell.mp3', 24, 'Describe what the puppy is doing', 'upload')
ON DUPLICATE KEY UPDATE file_name = VALUES(file_name);

INSERT INTO prediction_results (id, recording_id, child_id, risk_level, risk_score, confidence_pct, phoneme_clarity_score, vocabulary_diversity_score, fluency_rhythm_score, summary, recommendation) VALUES
(1, 1, 1, 'Moderate Risk', 54, 86, 62, 58, 71,
 'Placeholder screening indicates mild consonant cluster simplification and slightly reduced two-to-three word phrase frequency for 39 months.',
 'Begin daily 10-minute interactive sound imitation and picture-naming games. Schedule a follow-up screening in 4 weeks or consult a pediatric SLP for baseline evaluation.')
ON DUPLICATE KEY UPDATE risk_score = VALUES(risk_score);

INSERT INTO training_modules (id, child_id, title, category, target_age_group, duration_minutes, difficulty, description, is_completed) VALUES
(1, 1, 'Animal Sound Echoes', 'Phoneme Articulation', '24-48 months', 10, 'Beginner', 'Playful imitation of /m/, /b/, /p/, and /d/ sounds using friendly farm animal cards.', TRUE),
(2, 1, 'Two-Word Action Builders', 'Expressive Vocabulary', '24-42 months', 12, 'Beginner', 'Combine familiar nouns with simple action verbs like "puppy jump" and "ball roll".', FALSE),
(3, 1, 'Bubble Breath & Rhythm', 'Oral Motor & Fluency', '18-48 months', 8, 'Beginner', 'Gentle breath-control and syllable pacing games synchronized with popping bubbles.', FALSE),
(4, 1, 'Storybook Question Time', 'Receptive & Turn-Taking', '30-48 months', 15, 'Intermediate', 'Guided "who" and "what" prompts during shared picture-book reading.', FALSE)
ON DUPLICATE KEY UPDATE title = VALUES(title);

INSERT INTO progress_logs (id, child_id, week_label, clarity_score, vocabulary_words, sessions_completed, logged_at) VALUES
(1, 1, 'Week 1', 52, 68, 3, '2026-10-20'),
(2, 1, 'Week 2', 56, 79, 4, '2026-10-27'),
(3, 1, 'Week 3', 60, 92, 5, '2026-11-03'),
(4, 1, 'Week 4', 65, 108, 5, '2026-11-10'),
(5, 1, 'Week 5', 69, 124, 6, '2026-11-17'),
(6, 1, 'Week 6', 74, 141, 6, '2026-11-24')
ON DUPLICATE KEY UPDATE clarity_score = VALUES(clarity_score);
