select shops.channel, sum(tracking.amount)
from shops inner join
tracking on shops.merchant = tracking.merchant
group by channel order by sum asc;

