-- Total spending per category, biggest spending first.
-- Only expenses (amount < 0), so salary is excluded.

select category, sum(amount) as total 
from tracking where amount < 0 group by category 
order by total;

-- This will query will calculate the sum how much money was spent per month
select date_trunc('month', booked_at)::date as month, sum(amount) 
as total from tracking 
where amount < 0 group by month  order by month;

-- This will show in which most of the money was spent
select merchant, sum(amount) as total from tracking
where amount < 0 group by merchant order by total;

-- This will show in which year of the month most money was spent
select date_trunc('month',booked_at)::date as month, sum(amount) as total from tracking 
where amount < 0 group by month order by total limit 1 ;

select count(*), sum(amount) 
from tracking where merchant = 'Lidl' and amount
 is not null and booked_at >= '2025-01-01' and booked_at < '2026-01-01';