CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE
);

INSERT INTO users (name, email) VALUES
    ('Ivan', 'ivan@example.com'),
    ('Anna', 'anna@example.com'),
    ('Olena', 'olena@example.com')
ON CONFLICT (email) DO NOTHING;