SELECT *
FROM online_retail
WHERE invoiceno NOT LIKE 'C%' AND quantity > 0 AND unitprice > 0 AND stockcode IS NOT NULL
