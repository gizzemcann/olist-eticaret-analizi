SELECT strftime('%Y-%m', order_purchase_timestamp) AS ay,
       COUNT(*) AS siparis_sayisi
FROM orders
GROUP BY ay
ORDER BY ay;