-- SQLite
SELECT category, SUM(amount) AS total_spend
FROM transactions
GROUP BY category
ORDER BY total_spend DESC;

-- Total spend by category
SELECT category, SUM(amount) AS total_spend

