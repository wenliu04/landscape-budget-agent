import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "budget.db"


def main():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS materials (
            id INTEGER PRIMARY KEY,
            category TEXT NOT NULL,
            name TEXT NOT NULL,
            unit TEXT NOT NULL,
            cost_min REAL NOT NULL,
            cost_max REAL NOT NULL
        )
        """
    )

    existing = cur.execute("SELECT COUNT(*) FROM materials").fetchone()[0]
    if existing == 0:
        cur.executemany(
            "INSERT INTO materials (id, category, name, unit, cost_min, cost_max) VALUES (?, ?, ?, ?, ?, ?)",
            [
                (1, "plant", "Shrub Planting", "count", 45, 120),
                (2, "plant", "Tree Planting", "count", 250, 900),
                (3, "paver", "Concrete Paver Install", "sqft", 18, 35),
                (4, "paver", "Natural Stone Paver", "sqft", 30, 65),
                (5, "outdoor_kitchen", "Prefab Grill Island", "set", 3500, 9000),
                (6, "outdoor_kitchen", "Custom Outdoor Kitchen", "set", 12000, 45000),
            ],
        )

    conn.commit()
    conn.close()
    print(f"Initialized DB at {DB_PATH}")


if __name__ == "__main__":
    main()
