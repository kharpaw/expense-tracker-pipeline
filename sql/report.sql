-- Total spending per category, biggest spending first.
-- Only expenses (amount < 0), so salary is excluded.

select category, sum(amount) as total 
from tracking where amount < 0 group by category 
order by total;