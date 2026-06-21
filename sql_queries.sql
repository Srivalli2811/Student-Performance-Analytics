-- Student Performance Analytics: SQL Queries
-- Run against students.db (SQLite)

-- Query 1: Average score by test preparation course
SELECT "test preparation course", 
       ROUND(AVG(average_score), 1) as avg_score,
       COUNT(*) as num_students
FROM students
GROUP BY "test preparation course";

-- Query 2: Average score by parental education, ranked highest to lowest
SELECT "parental level of education",
       ROUND(AVG(average_score), 1) as avg_score,
       COUNT(*) as num_students
FROM students
GROUP BY "parental level of education"
ORDER BY avg_score DESC;

-- Query 3: Pass rate by lunch type (using CASE WHEN for conditional counting)
SELECT lunch,
       ROUND(100.0 * SUM(CASE WHEN result = 'Pass' THEN 1 ELSE 0 END) / COUNT(*), 1) as pass_rate_pct
FROM students
GROUP BY lunch;

SELECT * FROM students LIMIT 5;