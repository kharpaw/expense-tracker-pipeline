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