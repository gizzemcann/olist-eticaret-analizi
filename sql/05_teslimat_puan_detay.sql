SELECT o.order_id,
       CASE
           WHEN o.order_delivered_customer_date > o.order_estimated_delivery_date
           THEN 'Geç'
           ELSE 'Zamanında'
       END                    AS teslimat_durumu,
       AVG(r.review_score)    AS puan
FROM orders o
JOIN order_reviews r
     ON o.order_id = r.order_id
WHERE o.order_status = 'delivered'
  AND o.order_delivered_customer_date IS NOT NULL
GROUP BY o.order_id;