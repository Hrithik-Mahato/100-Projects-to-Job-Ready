SELECT p.name,SUM(s.qty*s.unit_price) AS revenue FROM sales s JOIN products p ON p.id=s.product_id GROUP BY p.id,p.name ORDER BY revenue DESC;
