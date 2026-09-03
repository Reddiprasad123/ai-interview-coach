CREATE DATABASE IF NOT EXISTS interview_coach;

USE interview_coach;

CREATE TABLE IF NOT EXISTS interview_sessions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    session_id VARCHAR(50),
    job_role VARCHAR(255),
    subcategory VARCHAR(255),
    question TEXT,
    user_answer TEXT,
    score INT,
    feedback TEXT,
    model_answer TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS session_summary (
    id INT AUTO_INCREMENT PRIMARY KEY,
    session_id VARCHAR(50),
    job_role VARCHAR(255),
    subcategory VARCHAR(255),
    avg_score FLOAT,
    total_questions INT,
    excellent_count INT,
    poor_count INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);