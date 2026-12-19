SELECT COALESCE(t.product_category_name_english,
                p.product_category_name,
                'bilinmiyor')            AS kategori,
       COUNT(DISTINCT oi.order_id)       AS siparis_sayisi,
       ROUND(SUM(oi.price), 2)           AS toplam_ciro
FROM order_items oi
JOIN products p
     ON oi.product_id = p.product_id
LEFT JOIN category_translation t
     ON p.product_category_name = t.product_category_name
GROUP BY kategori
ORDER BY toplam_ciro DESC
LIMIT 10;