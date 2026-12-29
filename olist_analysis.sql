-- Olist Brazilian E-Commerce: SQL Analysis (PostgreSQL)
-- Tables are named after the CSV files (products uses products_cleaned).
-- Revenue = item price of delivered orders (freight excluded).

-- Q1. What are the total orders, revenue and average order value?
SELECT COUNT(DISTINCT o.order_id) AS orders,
       ROUND(SUM(oi.price)::numeric, 2) AS revenue,
       ROUND((SUM(oi.price) / COUNT(DISTINCT o.order_id))::numeric, 2) AS avg_order_value
FROM olist_orders_dataset o
JOIN olist_order_items_dataset oi ON oi.order_id = o.order_id
WHERE o.order_status = 'delivered';

-- Q2. How does revenue change month by month?
WITH monthly AS (
    SELECT DATE_TRUNC('month', o.order_purchase_timestamp::timestamp)::date AS month,
           SUM(oi.price)::numeric AS revenue
    FROM olist_orders_dataset o
    JOIN olist_order_items_dataset oi ON oi.order_id = o.order_id
    WHERE o.order_status = 'delivered'
    GROUP BY 1
)
SELECT month,
       ROUND(revenue, 2) AS revenue,
       ROUND(100 * (revenue - LAG(revenue) OVER (ORDER BY month))
             / NULLIF(LAG(revenue) OVER (ORDER BY month), 0), 2) AS change_vs_previous_pct
FROM monthly
ORDER BY month;

-- Q3. Which 10 product categories earn the most?
SELECT COALESCE(t.product_category_name_english, p.product_category_name, 'unknown') AS category,
       ROUND(SUM(oi.price)::numeric, 2) AS revenue
FROM olist_order_items_dataset oi
JOIN olist_orders_dataset o ON o.order_id = oi.order_id
JOIN products_cleaned p ON p.product_id = oi.product_id
LEFT JOIN product_category_name_translation t ON t.product_category_name = p.product_category_name
WHERE o.order_status = 'delivered'
GROUP BY 1
ORDER BY revenue DESC
LIMIT 10;

-- Q4. Which states have the most customers and revenue?
SELECT c.customer_state,
       COUNT(DISTINCT c.customer_unique_id) AS customers,
       ROUND(SUM(oi.price)::numeric, 2) AS revenue
FROM olist_customers_dataset c
JOIN olist_orders_dataset o ON o.customer_id = c.customer_id
JOIN olist_order_items_dataset oi ON oi.order_id = o.order_id
WHERE o.order_status = 'delivered'
GROUP BY c.customer_state
ORDER BY revenue DESC;

-- Q5. What share of customers ordered more than once?
WITH per_customer AS (
    SELECT c.customer_unique_id, COUNT(*) AS orders
    FROM olist_customers_dataset c
    JOIN olist_orders_dataset o ON o.customer_id = c.customer_id
    WHERE o.order_status = 'delivered'
    GROUP BY c.customer_unique_id
)
SELECT ROUND(100.0 * COUNT(*) FILTER (WHERE orders > 1) / COUNT(*), 2) AS repeat_customer_pct
FROM per_customer;

-- Q6. Which payment types are used most?
SELECT payment_type,
       COUNT(DISTINCT order_id) AS orders,
       ROUND(SUM(payment_value)::numeric, 2) AS payment_value
FROM olist_order_payments_dataset
GROUP BY payment_type
ORDER BY payment_value DESC;

-- Q7. Do late deliveries get lower review scores?
SELECT CASE WHEN o.order_delivered_customer_date::date
                 > o.order_estimated_delivery_date::date
            THEN 'Late' ELSE 'On time' END AS delivery_status,
       COUNT(*) AS reviews,
       ROUND(AVG(r.review_score), 2) AS avg_review_score
FROM olist_orders_dataset o
JOIN olist_order_reviews_dataset r ON r.order_id = o.order_id
WHERE o.order_status = 'delivered'
  AND o.order_delivered_customer_date IS NOT NULL
GROUP BY 1;

-- Q8. Who are the top 3 sellers by revenue in each state?
WITH seller_revenue AS (
    SELECT s.seller_state, s.seller_id, SUM(oi.price) AS revenue
    FROM olist_sellers_dataset s
    JOIN olist_order_items_dataset oi ON oi.seller_id = s.seller_id
    JOIN olist_orders_dataset o ON o.order_id = oi.order_id
    WHERE o.order_status = 'delivered'
    GROUP BY s.seller_state, s.seller_id
),
ranked AS (
    SELECT *, DENSE_RANK() OVER (PARTITION BY seller_state ORDER BY revenue DESC) AS rnk
    FROM seller_revenue
)
SELECT seller_state, seller_id, ROUND(revenue::numeric, 2) AS revenue, rnk
FROM ranked
WHERE rnk <= 3
ORDER BY seller_state, rnk;
