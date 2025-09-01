with cte as (select sale_date,sum(price) as total,product,category from sales as s1 
join on products as s2
on s1.product_id  = s2.product_id
join stores as s3 
on s1.store_id = s3.store_id
group by s1.product, s2.category,s1.sale_date )
select total,product,category rank() over(partition by product, category order by total) as ranked  from cte 
where city = "germany" and toyear(sale_date) = 2023 and tomonth(sale_date) = 'july'
order by sale_date, product,category

