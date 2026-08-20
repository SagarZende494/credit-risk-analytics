-- Overall default rate
SELECT
    ROUND(100.0 * SUM(CASE WHEN "TARGET"=1 THEN 1 ELSE 0 END) / COUNT(*), 2) AS default_rate_pct
FROM applications;

-- Default rate by income type
SELECT "NAME_INCOME_TYPE",
       COUNT(*) AS total_applicants,
       ROUND(100.0 * SUM(CASE WHEN "TARGET"=1 THEN 1 ELSE 0 END) / COUNT(*), 2) AS default_rate_pct
FROM applications
GROUP BY "NAME_INCOME_TYPE"
ORDER BY default_rate_pct DESC;

-- Default rate by education level
SELECT "NAME_EDUCATION_TYPE",
       COUNT(*) AS total_applicants,
       ROUND(100.0 * SUM(CASE WHEN "TARGET"=1 THEN 1 ELSE 0 END) / COUNT(*), 2) AS default_rate_pct
FROM applications
GROUP BY "NAME_EDUCATION_TYPE"
ORDER BY default_rate_pct DESC;

-- Average loan-to-income ratio for defaulters vs non-defaulters
SELECT "TARGET",
       ROUND(AVG("LOAN_TO_INCOME_RATIO")::numeric, 2) AS avg_ratio,
       ROUND(AVG("AMT_INCOME_TOTAL")::numeric, 0) AS avg_income
FROM applications
GROUP BY "TARGET";