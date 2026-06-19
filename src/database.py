import sqlite3
from pathlib import Path
from config import DB_PATH

def init_db():
    """Initialize SQLite database with mock employee data."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Create employees table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS employees (
            id INTEGER PRIMARY KEY,
            name TEXT UNIQUE NOT NULL,
            department TEXT NOT NULL,
            location TEXT NOT NULL,
            gender TEXT,
            manager_id INTEGER,
            email TEXT,
            phone TEXT,
            FOREIGN KEY (manager_id) REFERENCES employees(id)
        )
    """)

    # Create locations table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS locations (
            id INTEGER PRIMARY KEY,
            location_name TEXT UNIQUE NOT NULL,
            latitude REAL,
            longitude REAL,
            region TEXT
        )
    """)

    # Insert mock locations
    locations = [
        ("Bangalore", 12.9716, 77.5946, "India"),
        ("San Francisco", 37.7749, -122.4194, "USA"),
        ("New York", 40.7128, -74.0060, "USA"),
        ("London", 51.5074, -0.1278, "UK"),
        ("Tokyo", 35.6762, 139.6503, "Japan"),
    ]
    cursor.executemany(
        "INSERT OR IGNORE INTO locations (location_name, latitude, longitude, region) VALUES (?, ?, ?, ?)",
        locations
    )

    # Insert mock employees (with gender)
    employees = [
        (1, "Raghav Kumar", "Engineering", "Bangalore", "Male", None, "raghav@company.com", "+91-98765-43210"),
        (2, "Priya Sharma", "Product", "Bangalore", "Female", 1, "priya@company.com", "+91-98765-43211"),
        (3, "John Smith", "Engineering", "San Francisco", "Male", 1, "john@company.com", "+1-650-555-1234"),
        (4, "Sarah Johnson", "Sales", "New York", "Female", None, "sarah@company.com", "+1-212-555-5678"),
        (5, "Emma Wilson", "Marketing", "London", "Female", 4, "emma@company.com", "+44-20-7946-0958"),
        (6, "Hiroshi Tanaka", "Operations", "Tokyo", "Male", None, "hiroshi@company.com", "+81-3-1234-5678"),
    ]
    cursor.executemany(
        """INSERT OR IGNORE INTO employees
           (id, name, department, location, gender, manager_id, email, phone)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
        employees
    )

    conn.commit()
    conn.close()
    print(f"Database initialized at {DB_PATH}")

def get_employee_by_name(name: str) -> dict:
    """Retrieve employee information by name."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, name, department, location, manager_id, email, phone
        FROM employees WHERE LOWER(name) LIKE LOWER(?)
    """, (f"%{name}%",))
    row = cursor.fetchone()
    conn.close()

    if row:
        return {
            "id": row[0],
            "name": row[1],
            "department": row[2],
            "location": row[3],
            "manager_id": row[4],
            "email": row[5],
            "phone": row[6]
        }
    return None

def get_location_coords(location_name: str) -> dict:
    """Get coordinates for a location."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        SELECT location_name, latitude, longitude, region
        FROM locations WHERE LOWER(location_name) LIKE LOWER(?)
    """, (f"%{location_name}%",))
    row = cursor.fetchone()
    conn.close()

    if row:
        return {
            "location": row[0],
            "latitude": row[1],
            "longitude": row[2],
            "region": row[3]
        }
    return None

def list_all_employees() -> list:
    """List all employees."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, department, location FROM employees")
    rows = cursor.fetchall()
    conn.close()

    return [
        {
            "id": row[0],
            "name": row[1],
            "department": row[2],
            "location": row[3]
        }
        for row in rows
    ]

if __name__ == "__main__":
    init_db()
