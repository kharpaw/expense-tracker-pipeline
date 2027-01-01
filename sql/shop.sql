select shops.channel, sum(tracking.amount)
from shops inner join
tracking on shops.merchant = tracking.merchant
group by channel order by sum asc;

--  this query will check from the right table to left and in which merchant amount is null
select shops.merchant, tracking.amount
 from tracking right join shops on
  tracking.merchant = shops.merchant where 
  tracking.amount is null order by merchant asc limit 1;


-- Number of transactions per online shop, biggest first.
select shops.merchant, 
count(tracking.transaction_id)  
from tracking right join shops
 on shops.merchant = tracking.merchant
  where channel = 'online' group by 
  shops.merchant order by count desc;


-- Merchants missing from the shops table, with their transaction count.
select tracking.merchant, 
count(tracking.transaction_id)
from tracking left join shops
on tracking.merchant=shops.merchant
where shops.merchant 
is null group by 
tracking.merchant order by count desc limit 6;

-- Shops with no transactions at all.
select shops.merchant
from shops
left join tracking on tracking.merchant = shops.merchant
where tracking.merchant is null;