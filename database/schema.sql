-- MySQL Schema for AI-Based Early Speech Delay Prediction & Training System
CREATE DATABASE IF NOT EXISTS speech_delay_db
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE speech_delay_db;

CREATE TABLE IF NOT EXISTS users (
  id INT AUTO_INCREMENT PRIMARY KEY,
  full_name VARCHAR(120) NOT NULL,
  email VARCHAR(160) NOT NULL UNIQUE,
  password_hash VARCHAR(255) NOT NULL,
  phone VARCHAR(30) DEFAULT NULL,
  role ENUM('parent', 'clinician') DEFAULT 'parent',
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS children (
  id INT AUTO_INCREMENT PRIMARY KEY,
  parent_id INT NOT NULL,
  full_name VARCHAR(120) NOT NULL,
  date_of_birth DATE NOT NULL,
  age_months INT NOT NULL,
  gender ENUM('male', 'female', 'other') DEFAULT 'other',
  primary_language VARCHAR(60) DEFAULT 'English',
  known_conditions VARCHAR(255) DEFAULT 'None reported',
  notes TEXT,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (parent_id) REFERENCES users(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS speech_recordings (
  id INT AUTO_INCREMENT PRIMARY KEY,
  child_id INT NOT NULL,
  file_name VARCHAR(255) NOT NULL,
  file_path VARCHAR(500) NOT NULL,
  duration_seconds INT DEFAULT 0,
  prompt_used VARCHAR(255) DEFAULT 'Free speech sample',
  source_type ENUM('microphone', 'upload') DEFAULT 'microphone',
  recorded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (child_id) REFERENCES children(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS prediction_results (
  id INT AUTO_INCREMENT PRIMARY KEY,
  recording_id INT NOT NULL,
  child_id INT NOT NULL,
  risk_level ENUM('Low Risk', 'Moderate Risk', 'High Risk') NOT NULL,
  risk_score INT NOT NULL,
  confidence_pct INT NOT NULL,
  phoneme_clarity_score INT NOT NULL,
  vocabulary_diversity_score INT NOT NULL,
  fluency_rhythm_score INT NOT NULL,
  summary TEXT NOT NULL,
  recommendation TEXT NOT NULL,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (recording_id) REFERENCES speech_recordings(id) ON DELETE CASCADE,
  FOREIGN KEY (child_id) REFERENCES children(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS training_modules (
  id INT AUTO_INCREMENT PRIMARY KEY,
  child_id INT NOT NULL,
  title VARCHAR(160) NOT NULL,
  category VARCHAR(80) NOT NULL,
  target_age_group VARCHAR(50) NOT NULL,
  duration_minutes INT NOT NULL,
  difficulty ENUM('Beginner', 'Intermediate', 'Advanced') DEFAULT 'Beginner',
  description TEXT NOT NULL,
  is_completed BOOLEAN DEFAULT FALSE,
  FOREIGN KEY (child_id) REFERENCES children(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS progress_logs (
  id INT AUTO_INCREMENT PRIMARY KEY,
  child_id INT NOT NULL,
  week_label VARCHAR(40) NOT NULL,
  clarity_score INT NOT NULL,
  vocabulary_words INT NOT NULL,
  sessions_completed INT NOT NULL,
  logged_at DATE NOT NULL,
  FOREIGN KEY (child_id) REFERENCES children(id) ON DELETE CASCADE
);
