with clicks as (
    select product_id, count(*) as click_count
    from {{ ref('stg_clicks') }}
    group by product_id
),

orders as (
    select product_id, count(*) as total_orders, avg(price) as avg_price
    from {{ ref('stg_orders') }}
    group by product_id
)

select
    c.product_id,
    c.click_count,
    o.total_orders,
    o.avg_price,
    (c.click_count * 0.4 + o.total_orders * 0.6) as score
from clicks c
left join orders o
    on c.product_id = o.product_id
