-- Total number of survey responses

-- Dowry or Gifts? - Combined SQL Analysis

-- 1. Total responses
SELECT COUNT(*) AS total_responses
FROM survey_responses;

-- 2. Marital status
SELECT marital_status, COUNT(*) AS total
FROM survey_responses
GROUP BY marital_status;

-- 3. Dowry prevalence
SELECT dowry_prevalence, COUNT(*) AS total
FROM survey_responses
GROUP BY dowry_prevalence;

-- 4. Financial pressure
SELECT financial_pressure, COUNT(*) AS total
FROM survey_responses
GROUP BY financial_pressure;

-- 5. Reasons for dowry
SELECT reasons_for_dowry, COUNT(*) AS total
FROM survey_responses
GROUP BY reasons_for_dowry;