-- Total spending per category, biggest spending first.
-- Only expenses (amount < 0), so salary is excluded.

select category, sum(amount) as total 
from tracking where amount < 0 group by category 
order by total;

-- This will query will calculate the sum how much money was spent per month
select date_trunc('month', booked_at)::date as month, sum(amount) 
as total from tracking 
where amount < 0 group by month  order by month;