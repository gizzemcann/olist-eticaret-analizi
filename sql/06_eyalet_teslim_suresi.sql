SELECT o.order_id,
       c.customer_state AS eyalet,
       julianday(o.order_delivered_customer_date)
         - julianday(o.order_purchase_timestamp)       AS teslim_suresi_gun,
       CASE
           WHEN o.order_delivered_customer_date > o.order_estimated_delivery_date
           THEN 1 ELSE 0
       END                                              AS gec_mi
FROM orders o
JOIN customers c
     ON o.customer_id = c.customer_id
WHERE o.order_status = 'delivered'
  AND o.order_delivered_customer_date IS NOT NULL;