-- Write your query below
select c.customer_id, c.customer_name from customers as c 
WHERE c.customer_id not in (select distinct o.customer_id from orders as o where o.product_name = 'C') and
c.customer_id in (select distinct o.customer_id from orders as o where o.product_name = 'A') and
c.customer_id in (select distinct o.customer_id from orders as o where o.product_name = 'B') order by c.customer_name