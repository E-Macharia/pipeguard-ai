CREATE TABLE IF NOT EXISTS pipeline_readings (

    id SERIAL PRIMARY KEY,

    timestamp TIMESTAMP,

    pipeline_id VARCHAR(50),

    location VARCHAR(100),

    product_type VARCHAR(50),

    flow_in FLOAT,

    flow_out FLOAT,

    pressure FLOAT,

    temperature FLOAT,

    product_loss FLOAT,

    status VARCHAR(20)

);



CREATE TABLE IF NOT EXISTS shrinkage_events (

    id SERIAL PRIMARY KEY,

    pipeline_id VARCHAR(50),

    timestamp TIMESTAMP,

    loss_volume FLOAT,

    risk_level VARCHAR(20),

    confidence FLOAT

);