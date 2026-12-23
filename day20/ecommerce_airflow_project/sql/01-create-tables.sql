-- 1. Valid orders
CREATE TABLE IF NOT EXISTS orders (
    order_id TEXT PRIMARY KEY,
    customer_id BIGINT,
    amount NUMERIC(12,2) NOT NULL,
    status TEXT NOT NULL
);

-- 2. Rejected orders
CREATE TABLE IF NOT EXISTS rejected_orders (
    order_id TEXT PRIMARY KEY,
    customer_id BIGINT,
    amount NUMERIC(12,2),
    status TEXT,
    rejection_reason TEXT NOT NULL,
    rejected_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP
);

-- 3. Order pipeline staging
CREATE TABLE IF NOT EXISTS order_pipeline_staging (
    order_id TEXT PRIMARY KEY,
    customer_id BIGINT,
    amount NUMERIC(12,2),
    status TEXT,
    is_valid BOOLEAN NOT NULL,
    rejection_reason TEXT,
    processed_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP
);
