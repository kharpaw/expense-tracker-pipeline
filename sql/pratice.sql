-- Lidl in 2025: number of purchases and total spent.
-- Rows without an amount are excluded.
select count(*), sum(amount)
from tracking
where merchant = 'Lidl'
  and amount is not null
  and booked_at >= '2025-01-01'
  and booked_at < '2026-01-01';

-- Number of card payments per category.
select category, count(*) as payments
from tracking
where payment_method = 'card'
group by category
order by payments desc;

-- Merchants with more than 5,000 transactions.
select merchant, count(*) as transactions
from tracking
group by merchant
having count(*) > 5000
order by transactions desc;


-- THis query will find the average of the total merchant and round the number into 2 decimal
select merchant, round(avg(amount),2)from
 tracking where amount < 0 group by merchant
  having avg(amount) < -100 order by round;

  -- Merchants with more than 100,000 € spent in 2025, biggest first.
select merchant, sum(amount) as total
from tracking
where amount < 0
  and booked_at between '2025-01-01' and '2025-12-31'
group by merchant
having sum(amount) < -100000
order by total;

-- Query find in which year of the day which day most amount was spent
  select booked_at as date, sum(amount)
   from tracking where amount < 0 group
    by date having sum(amount) < - 10000 
    order by sum;


  