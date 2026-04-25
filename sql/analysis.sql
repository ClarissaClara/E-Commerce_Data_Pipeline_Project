/* 
1. Revenue Analysis
Total Revenue
*/
SELECT ROUND(SUM(price + freight_value)::numeric, 2) AS total_revenue
FROM orders_full;
/* 
Monthly Revenue Trends
*/
SELECT 
    TO_CHAR(order_purchase_timestamp::timestamp, 'YYYY-MM') AS month,
    ROUND(SUM(price + freight_value)::numeric, 2) AS revenue
FROM orders_full
GROUP BY month
ORDER BY month ASC;
/* 
Revenue by State
*/
SELECT 
    customer_state,
    ROUND(SUM(price + freight_value)::numeric, 2) AS revenue
FROM orders_full
GROUP BY customer_state
ORDER BY revenue DESC;


/* 
2. Customer Behavior
Repeat vs One-Time Customers
*/
SELECT 
    customer_id,
    COUNT(order_id) AS total_orders
FROM orders_full
GROUP BY customer_id
ORDER BY total_orders DESC;
/* 
Customer Segmentation
*/
WITH customer_orders AS (
    SELECT
        customer_id,
        COUNT(order_id) AS total_orders
    FROM orders_full
    GROUP BY customer_id
)
SELECT 
    CASE 
        WHEN total_orders = 1 THEN 'One-time'
        ELSE 'Repeat'
    END AS customer_type,
    COUNT(*) AS num_customers
FROM customer_orders
GROUP BY customer_type;
/* 
Average Order Value
*/
SELECT 
    ROUND(AVG(price + freight_value)::numeric, 2) AS avg_order_value
FROM orders_full;


/* 
3. Delivery Performance
Average Delivery Time (days)
*/
SELECT 
    ROUND(AVG(
        order_delivered_customer_date::date 
        - order_purchase_timestamp::date
    ), 2) AS avg_delivery_days
FROM orders_full;
/* 
Late Deliveries
*/
SELECT 
    COUNT(*) AS late_orders
FROM orders_full
WHERE order_delivered_customer_date > order_estimated_delivery_date;
/* 
Late Delivery Rate
*/
SELECT 
    ROUND(
        COUNT(*) FILTER (WHERE order_delivered_customer_date > order_estimated_delivery_date)  * 100.0 / COUNT(*), 
    2) AS late_delivery_percentage
FROM orders_full;

/* 
4. Customer Satisfaction
Average Review Score
*/
SELECT 
    ROUND(AVG(review_score), 2) AS avg_rating
FROM orders_full;
/* 
Reviews vs Delivery Speed
*/
SELECT 
    CASE 
        WHEN order_delivered_customer_date > order_estimated_delivery_date 
        THEN 'Late'
        ELSE 'On Time'
    END AS delivery_status,
    ROUND(AVG(review_score), 2) AS avg_rating
FROM orders_full
GROUP BY delivery_status;


/* 
5. Product and Category Anaysis
Top Categories
*/
SELECT 
    product_category_name,
    COUNT(*) AS total_orders
FROM orders_full
GROUP BY product_category_name
ORDER BY total_orders DESC
LIMIT 10;
/* 
Revenue by Category
*/
SELECT 
    product_category_name,
    ROUND(SUM(price + freight_value)::numeric, 2) AS revenue
FROM orders_full
GROUP BY product_category_name
ORDER BY revenue DESC;


/* 
6. Seller Performance
Top Seller
*/
SELECT 
    seller_id,
    ROUND(SUM(price + freight_value)::numeric, 2) AS revenue
FROM orders_full
GROUP BY seller_id
ORDER BY revenue DESC
LIMIT 10;
/* 
Seller Review Performance
*/
SELECT 
    seller_id,
    ROUND(AVG(review_score), 2) AS avg_rating
FROM orders_full
GROUP BY seller_id
ORDER BY avg_rating DESC;