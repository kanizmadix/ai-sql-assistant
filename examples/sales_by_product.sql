SELECT p.id AS product_id, p.name, s.orders, s.sales,
       COALESCE(r.reviews, 0) AS reviews, r.rating
FROM products p
JOIN (
    SELECT product_id, COUNT(*) AS orders,
           ROUND(SUM(total), 2) AS sales
    FROM orders WHERE status = 'completed'
    GROUP BY product_id
) s ON s.product_id = p.id
LEFT JOIN (
    SELECT product_id, COUNT(*) AS reviews,
           ROUND(AVG(rating), 2) AS rating
    FROM reviews GROUP BY product_id
) r ON r.product_id = p.id
ORDER BY s.sales DESC, p.id;
