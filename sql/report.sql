-- Only expenses (amount < 0) are counted, so salary is excluded.

-- Total spending per category, biggest first.
select category, sum(amount) as total
from tracking
where amount < 0
group by category
order by total;

-- Total spending per month.
select date_trunc('month', booked_at)::date as month,
       sum(amount) as total
from tracking
where amount < 0
group by month
order by month;

-- Total spending per merchant, biggest first.
select merchant, sum(amount) as total
from tracking
where amount < 0
group by merchant
order by total;

-- The month with the highest spending.
select date_trunc('month', booked_at)::date as month,
       sum(amount) as total
from tracking
where amount < 0
group by month
order by total
limit 1;
