SELECT o.order_id,
       p.payment_type                                   AS odeme_tipi,
       COALESCE(t.product_category_name_english,
                pr.product_category_name)               AS kategori
FROM orders o
JOIN order_payments p
     ON o.order_id = p.order_id
    AND p.payment_sequential = 1
JOIN order_items oi
     ON o.order_id = oi.order_id
    AND oi.order_item_id = 1
JOIN products pr
     ON oi.product_id = pr.product_id
LEFT JOIN category_translation t
     ON pr.product_category_name = t.product_category_name
WHERE o.order_status = 'delivered'
  AND pr.product_category_name IS NOT NULL;