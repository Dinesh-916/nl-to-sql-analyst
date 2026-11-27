import os
import pandas as pd
from sqlalchemy import create_engine, text, inspect

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./enterprise_sales.db")
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False} if "sqlite" in DATABASE_URL else {})

def seed_database():
    inspector = inspect(engine)
    if "orders" in inspector.get_table_names():
        return

    with engine.begin() as conn:
        conn.execute(text("""
            CREATE TABLE customers (
                customer_id INTEGER PRIMARY KEY,
                name TEXT,
                region TEXT,
                segment TEXT
            )
        """))
        conn.execute(text("""
            CREATE TABLE products (
                product_id INTEGER PRIMARY KEY,
                product_name TEXT,
                category TEXT,
                unit_price REAL
            )
        """))
        conn.execute(text("""
            CREATE TABLE orders (
                order_id INTEGER PRIMARY KEY,
                customer_id INTEGER,
                product_id INTEGER,
                quantity INTEGER,
                total_revenue REAL,
                order_date TEXT,
                FOREIGN KEY(customer_id) REFERENCES customers(customer_id),
                FOREIGN KEY(product_id) REFERENCES products(product_id)
            )
        """))

        conn.execute(text("""
            INSERT INTO customers VALUES
            (1, 'Apex Retail', 'South', 'Enterprise'),
            (2, 'Nova Tech', 'West', 'Mid-Market'),
            (3, 'Zenith Logistics', 'North', 'Enterprise'),
            (4, 'CloudNine Labs', 'South', 'Startup'),
            (5, 'Metro Mart', 'East', 'Mid-Market'),
            (6, 'Vanguard Health', 'West', 'Enterprise')
        """))

        conn.execute(text("""
            INSERT INTO products VALUES
            (101, 'AI Analytics Suite', 'Software', 1200.0),
            (102, 'Cloud Storage Pro', 'Infrastructure', 450.0),
            (103, 'Security Shield', 'Cybersecurity', 800.0),
            (104, 'Edge Gateway', 'Hardware', 650.0)
        """))

        conn.execute(text("""
            INSERT INTO orders VALUES
            (1001, 1, 101, 5, 6000.0, '2026-01-15'),
            (1002, 2, 102, 10, 4500.0, '2026-01-22'),
            (1003, 3, 103, 4, 3200.0, '2026-02-05'),
            (1004, 1, 102, 8, 3600.0, '2026-02-18'),
            (1005, 4, 101, 2, 2400.0, '2026-03-02'),
            (1006, 5, 104, 6, 3900.0, '2026-03-14'),
            (1007, 6, 101, 7, 8400.0, '2026-04-09'),
            (1008, 3, 102, 12, 5400.0, '2026-04-21'),
            (1009, 2, 103, 5, 4000.0, '2026-05-11'),
            (1010, 6, 104, 9, 5850.0, '2026-05-27'),
            (1011, 1, 103, 6, 4800.0, '2026-06-12'),
            (1012, 4, 102, 4, 1800.0, '2026-06-25')
        """))

def get_schema_summary() -> str:
    inspector = inspect(engine)
    lines = []
    for table_name in inspector.get_table_names():
        cols = [f"{col['name']} ({col['type']})" for col in inspector.get_columns(table_name)]
        lines.append(f"Table `{table_name}`: {', '.join(cols)}")
    return "\n".join(lines)

def execute_read_only_sql(query: str) -> pd.DataFrame:
    cleaned = query.strip().rstrip(";")
    upper_q = cleaned.upper()
    forbidden = ("DROP ", "DELETE ", "UPDATE ", "INSERT ", "ALTER ", "TRUNCATE ", "REPLACE ")
    if not upper_q.startswith("SELECT") and not upper_q.startswith("WITH"):
        raise ValueError("Security Guardrail: Only read-only SELECT queries are permitted.")
    if any(word in upper_q for word in forbidden):
        raise ValueError("Security Guardrail: Destructive SQL keywords are blocked.")

    with engine.connect() as conn:
        return pd.read_sql_query(text(cleaned), conn)
