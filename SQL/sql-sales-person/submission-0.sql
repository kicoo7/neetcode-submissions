-- Write your query below
select s.name from sales_person as s where s.sales_id not in
(SELECT distinct o.sales_id from orders as o left join company as c on o.com_id = c.com_id where c.name = 'CRIMSON')