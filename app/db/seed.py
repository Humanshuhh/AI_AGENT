import os
import sqlite3
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

DEFAULT_DB_PATH = Path("dev.db")


def get_sqlite_path() -> Path:
    db_url = os.getenv("DATABASE_URL", "sqlite:///./dev.db")
    if not db_url.startswith("sqlite:///"):
        raise ValueError(
            f"seed.py currently expects a sqlite:/// URL for Week 1 local dev, got: {db_url}"
        )
    raw_path = db_url.removeprefix("sqlite:///")
    return Path(raw_path) if raw_path else DEFAULT_DB_PATH


CUSTOMERS = [
    ("cust_101", "Aarav Sharma", "aarav.sharma@example.com", "gold", "IN-JH", "2024-02-14"),
    ("cust_102", "Priya Nair", "priya.nair@example.com", "silver", "IN-KA", "2024-05-20"),
    ("cust_103", "Rohan Verma", "rohan.verma@example.com", "standard", "IN-DL", "2024-08-03"),
    ("cust_104", "Meera Iyer", "meera.iyer@example.com", "gold", "IN-MH", "2023-11-11"),
    ("cust_105", "Kabir Das", "kabir.das@example.com", "standard", "IN-WB", "2025-01-09"),
    ("cust_106", "Ananya Rao", "ananya.rao@example.com", "gold", "US-CA", "2023-09-28"),
    ("cust_107", "Vikram Joshi", "vikram.joshi@example.com", "silver", "US-NY", "2024-06-15"),
    ("cust_108", "Sneha Kulkarni", "sneha.k@example.com", "standard", "EU-DE", "2025-01-22"),
    ("cust_109", "Devansh Gupta", "devansh.g@example.com", "silver", "IN-TN", "2024-03-30"),
    ("cust_110", "Nandini Bose", "nandini.b@example.com", "gold", "US-TX", "2023-07-19"),
]

# Ground-truth anchors for evals:
# - Total March 2026 orders = 8
# - cust_104 has 3 March 2026 orders totaling $410.00 (eligible for instant Gold refund < $500)
# - ord_5009 ($780.00) exceeds the $500 Gold instant-refund cap and requires approval
ORDERS = [
    ("ord_5001", "cust_101", "2026-02-18", "delivered", 145.00, "Z1"),
    ("ord_5002", "cust_102", "2026-02-24", "delivered", 89.50, "Z1"),
    ("ord_5003", "cust_104", "2026-03-02", "delivered", 120.00, "Z1"),
    ("ord_5004", "cust_104", "2026-03-11", "delivered", 150.00, "Z1"),
    ("ord_5005", "cust_104", "2026-03-19", "delayed", 140.00, "Z1"),
    ("ord_5006", "cust_101", "2026-03-05", "delivered", 310.00, "Z1"),
    ("ord_5007", "cust_103", "2026-03-08", "cancelled", 65.00, "Z1"),
    ("ord_5008", "cust_106", "2026-03-14", "delivered", 220.00, "Z2"),
    ("ord_5009", "cust_106", "2026-03-21", "delayed", 780.00, "Z2"),
    ("ord_5010", "cust_107", "2026-03-27", "shipped", 195.00, "Z2"),
    ("ord_5011", "cust_108", "2026-03-29", "processing", 110.00, "Z3"),
    ("ord_5012", "cust_109", "2026-04-02", "delivered", 260.00, "Z1"),
    ("ord_5013", "cust_110", "2026-04-06", "delivered", 430.00, "Z2"),
    ("ord_5014", "cust_105", "2026-04-10", "shipped", 55.00, "Z1"),
]

TICKETS = [
    ("tkt_901", "cust_104", "ord_5005", "open", "high", "Shipment stalled at Mumbai hub for 6 days", "2026-03-25"),
    ("tkt_902", "cust_106", "ord_5009", "open", "critical", "Damaged enterprise hardware on arrival; requesting full refund", "2026-03-24"),
    ("tkt_903", "cust_103", "ord_5007", "resolved", "low", "Duplicate charge after cancellation", "2026-03-09"),
    ("tkt_904", "cust_101", "ord_5006", "closed", "low", "Requested GST invoice copy", "2026-03-07"),
    ("tkt_905", "cust_108", "ord_5011", "open", "medium", "Customs clearance address verification", "2026-03-31"),
    ("tkt_906", "cust_110", "ord_5013", "resolved", "medium", "Delivery slot reschedule", "2026-04-05"),
]


DDL_STATEMENTS = [
    "DROP TABLE IF EXISTS support_tickets;",
    "DROP TABLE IF EXISTS orders;",
    "DROP TABLE IF EXISTS customers;",
    """
    CREATE TABLE customers (
        customer_id TEXT PRIMARY KEY,
        full_name TEXT NOT NULL,
        email TEXT NOT NULL UNIQUE,
        tier TEXT NOT NULL CHECK (tier IN ('standard', 'silver', 'gold')),
        region_code TEXT NOT NULL,
        created_at TEXT NOT NULL
    );
    """,
    """
    CREATE TABLE orders (
        order_id TEXT PRIMARY KEY,
        customer_id TEXT NOT NULL,
        order_date TEXT NOT NULL,
        status TEXT NOT NULL CHECK (status IN ('processing', 'shipped', 'delivered', 'delayed', 'cancelled')),
        amount_usd NUMERIC(10, 2) NOT NULL,
        shipping_zone TEXT NOT NULL,
        FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
    );
    """,
    """
    CREATE TABLE support_tickets (
        ticket_id TEXT PRIMARY KEY,
        customer_id TEXT NOT NULL,
        order_id TEXT NOT NULL,
        status TEXT NOT NULL CHECK (status IN ('open', 'resolved', 'closed')),
        priority TEXT NOT NULL CHECK (priority IN ('low', 'medium', 'high', 'critical')),
        summary TEXT NOT NULL,
        created_at TEXT NOT NULL,
        FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
        FOREIGN KEY (order_id) REFERENCES orders(order_id)
    );
    """,
    "CREATE INDEX idx_orders_customer_id ON orders(customer_id);",
    "CREATE INDEX idx_orders_order_date ON orders(order_date);",
    "CREATE INDEX idx_tickets_status ON support_tickets(status);",
]


def seed_database(db_path: Path | None = None) -> None:
    target_path = db_path or get_sqlite_path()
    conn = sqlite3.connect(target_path)
    try:
        conn.execute("PRAGMA foreign_keys = ON;")
        with conn:
            for ddl in DDL_STATEMENTS:
                conn.execute(ddl)

            conn.executemany(
                """
                INSERT INTO customers (customer_id, full_name, email, tier, region_code, created_at)
                VALUES (?, ?, ?, ?, ?, ?);
                """,
                CUSTOMERS,
            )
            conn.executemany(
                """
                INSERT INTO orders (order_id, customer_id, order_date, status, amount_usd, shipping_zone)
                VALUES (?, ?, ?, ?, ?, ?);
                """,
                ORDERS,
            )
            conn.executemany(
                """
                INSERT INTO support_tickets (ticket_id, customer_id, order_id, status, priority, summary, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?);
                """,
                TICKETS,
            )
        print(
            f"Seeded {target_path.resolve()} successfully: "
            f"{len(CUSTOMERS)} customers, {len(ORDERS)} orders, {len(TICKETS)} tickets."
        )
    finally:
        conn.close()


if __name__ == "__main__":
    seed_database()