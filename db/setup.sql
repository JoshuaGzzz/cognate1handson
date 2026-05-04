-- =============================================================
-- Cloud Monitor Database Setup Script
-- Run this in your MySQL console: sudo mysql -u root -p
-- Then: source /path/to/this/file/setup.sql
-- =============================================================

-- Step 1: Create the database
CREATE DATABASE IF NOT EXISTS cloud_monitor;
USE cloud_monitor;

-- Step 2: Create the initial access_logs table (Hands-on Activity)
CREATE TABLE IF NOT EXISTS access_logs (
    id           INT AUTO_INCREMENT PRIMARY KEY,
    access_time  TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    user_ip      VARCHAR(50)
);

-- Step 3: Lab Assessment 2 - Add status_message column
ALTER TABLE access_logs
    ADD COLUMN IF NOT EXISTS status_message VARCHAR(255);

-- Verify structure
DESCRIBE access_logs;

-- Step 4: Create a dedicated user for Flask
CREATE USER IF NOT EXISTS 'cloud_user'@'localhost' IDENTIFIED BY 'password123';
GRANT ALL PRIVILEGES ON cloud_monitor.* TO 'cloud_user'@'localhost';
FLUSH PRIVILEGES;

-- Done!
SELECT 'Database setup complete!' AS result;
