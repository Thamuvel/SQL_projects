CREATE INDEX idx_orders_date ON orders(order_date);
CREATE INDEX idx_items_order ON order_items(order_id);

ALTER TABLE orders
PARTITION BY RANGE(order_date);
