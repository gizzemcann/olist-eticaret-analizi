SELECT CASE
           WHEN o.order_delivered_customer_date > o.order_estimated_delivery_date
           THEN 'Geç'
           ELSE 'Zamanında'
       END                              AS teslimat_durumu,
       COUNT(*)                         AS siparis_sayisi,
       ROUND(AVG(r.review_score), 2)    AS ortalama_puan
FROM orders o
JOIN order_reviews r
     ON o.order_id = r.order_id
WHERE o.order_status = 'delivered'
  AND o.order_delivered_customer_date IS NOT NULL
GROUP BY teslimat_durumu;