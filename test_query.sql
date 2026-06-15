-- Optimized SQL Query
-- Replaced SELECT * with explicit columns to optimize network and disk I/O.
-- Converted inefficient IN subquery to INNER JOIN to leverage indexes.
SELECT 
    o.order_id,
    o.user_id,
    o.order_date,
    o.total_amount
FROM orders o
INNER JOIN users u ON o.user_id = u.user_id
WHERE u.country = 'United States'
  AND o.order_date > '2023-01-01'
ORDER BY o.order_date DESC;
