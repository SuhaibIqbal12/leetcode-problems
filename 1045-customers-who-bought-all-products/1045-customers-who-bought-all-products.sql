select customer_id from customer
group by customer_id having 
count(distinct product_key)>=(select count(product_key) from product)  ##like first we are taking the count products purchases by consumer id  then we are comparing  with no of products avialble in the market and the prodicts which we have purchased