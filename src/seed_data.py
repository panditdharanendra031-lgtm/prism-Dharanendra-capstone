#!/usr/bin/env python3
"""
PRISM Database Seeding Script - Generate 500+ Employees across 12 Cities
Creates realistic employee data for enterprise-scale testing.
"""

import sqlite3
from pathlib import Path
from config import DB_PATH
import random

# 12 Global Cities with Coordinates
CITIES = [
    ("Bangalore", 12.9716, 77.5946, "India"),
    ("Mumbai", 19.0760, 72.8777, "India"),
    ("Delhi", 28.7041, 77.1025, "India"),
    ("San Francisco", 37.7749, -122.4194, "USA"),
    ("New York", 40.7128, -74.0060, "USA"),
    ("Austin", 30.2672, -97.7431, "USA"),
    ("London", 51.5074, -0.1278, "UK"),
    ("Berlin", 52.5200, 13.4050, "Germany"),
    ("Paris", 48.8566, 2.3522, "France"),
    ("Tokyo", 35.6762, 139.6503, "Japan"),
    ("Singapore", 1.3521, 103.8198, "Singapore"),
    ("Sydney", -33.8688, 151.2093, "Australia"),
]

# Departments
DEPARTMENTS = [
    "Engineering",
    "Product",
    "Sales",
    "Marketing",
    "Operations",
    "HR",
    "Finance",
    "Support",
    "Security",
    "DevOps",
]

# Name datasets for realistic names
FIRST_NAMES = {
    "India": ["Raghav", "Priya", "Arjun", "Neha", "Vikram", "Anjali", "Rohan", "Divya", "Aditya", "Pooja",
              "Sanjay", "Shreya", "Nikhil", "Isha", "Raj", "Riya", "Akshay", "Nisha", "Amit", "Ananya"],
    "USA": ["John", "Sarah", "Michael", "Emma", "David", "Jessica", "James", "Lisa", "Robert", "Mary",
            "William", "Patricia", "Richard", "Jennifer", "Joseph", "Linda", "Charles", "Barbara", "Christopher", "Susan"],
    "UK": ["Oliver", "Amelia", "George", "Olivia", "Harry", "Emily", "Jack", "Poppy", "Jacob", "Isla",
           "Charlie", "Jessica", "Thomas", "Sophie", "Matthew", "Lily", "James", "Grace", "Benjamin", "Chloe"],
    "Germany": ["Lukas", "Emma", "Leon", "Marie", "Liam", "Sophie", "Elias", "Mia", "Noah", "Hannah",
                "Alexander", "Anna", "Maximilian", "Lena", "Paul", "Clara", "Louis", "Sophia", "Ben", "Charlotte"],
    "France": ["Luc", "Marie", "Jean", "Sophie", "Pierre", "Emma", "Michel", "Anne", "Philippe", "Camille",
               "Marc", "Louise", "Olivier", "Isabelle", "Andre", "Helene", "Claude", "Francoise", "Benoit", "Monique"],
    "Japan": ["Hiroshi", "Yuki", "Takeshi", "Akira", "Kenji", "Sakura", "Taro", "Hana", "Masao", "Michiko",
              "Noboru", "Fumiko", "Isamu", "Tomoe", "Haruto", "Yara", "Yamato", "Aiko", "Jiro", "Emiko"],
    "Singapore": ["Wei", "Hui", "Ming", "Ling", "Zhen", "Mei", "Jun", "Yan", "Xiao", "Tian",
                  "Raj", "Priya", "Ahmad", "Fatima", "Ali", "Noor", "Hassan", "Amina", "Arjun", "Divya"],
    "Australia": ["James", "Emma", "Michael", "Olivia", "Daniel", "Sophie", "Matthew", "Isabella", "Andrew", "Ava",
                  "Chris", "Charlotte", "Joshua", "Amelia", "Tyler", "Mia", "Luke", "Harper", "Jack", "Evelyn"],
}

LAST_NAMES = {
    "India": ["Kumar", "Sharma", "Singh", "Patel", "Reddy", "Gupta", "Rao", "Sinha", "Mishra", "Bhat",
              "Desai", "Vaidya", "Kulkarni", "Nair", "Iyer", "Pillai", "Das", "Dutta", "Joshi", "Verma"],
    "USA": ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis", "Rodriguez", "Martinez",
            "Hernandez", "Lopez", "Gonzalez", "Wilson", "Anderson", "Thomas", "Taylor", "Moore", "Jackson", "Martin"],
    "UK": ["Smith", "Johnson", "Williams", "Brown", "Jones", "Davies", "Evans", "Wilson", "Allen", "Thomas",
           "Roberts", "Robertson", "Grant", "Campbell", "Parker", "Edwards", "Collins", "Reeves", "Morris", "Rogers"],
    "Germany": ["Mueller", "Schmidt", "Schneider", "Fischer", "Weber", "Meyer", "Wagner", "Becker", "Schulz", "Hoffmann",
                "Schroder", "Koch", "Bauer", "Klein", "Wolf", "Neumann", "Schwarz", "Zimmerman", "Braun", "Kruger"],
    "France": ["Martin", "Bernard", "Dubois", "Thomas", "Robert", "Richard", "Petit", "Durand", "Lefevre", "Moreau",
               "Simon", "Laurent", "Lefebvre", "Michel", "Garcia", "David", "Bertrand", "Roux", "Vincent", "Fournier"],
    "Japan": ["Tanaka", "Suzuki", "Watanabe", "Yamamoto", "Yamada", "Sasaki", "Yamagata", "Ito", "Nakamura", "Kobayashi",
              "Kato", "Yoshida", "Yamashita", "Shimizu", "Inoue", "Kimura", "Hayashi", "Matsubara", "Okada", "Murakami"],
    "Singapore": ["Tan", "Lee", "Wong", "Lim", "Ong", "Chua", "Tay", "Ng", "Goh", "Quek",
                  "Kumar", "Sharma", "Singh", "Patel", "Raj", "Menon", "Desai", "Nair", "Iyer", "Pillai"],
    "Australia": ["Smith", "Jones", "Williams", "Brown", "Wilson", "Johnson", "Taylor", "White", "Martin", "Thompson",
                  "Anderson", "Thomas", "Moore", "Jackson", "Miller", "Harris", "Davis", "Robinson", "Roberts", "Wood"],
}

def get_region(city):
    """Get region for a city."""
    return next((r for c, _, _, r in CITIES if c == city), "Unknown")

def generate_email(first_name, last_name, domain="company.com"):
    """Generate email from name."""
    base = f"{first_name.lower()}.{last_name.lower()}"
    return f"{base}@{domain}"

def generate_phone(region):
    """Generate phone number based on region."""
    country_codes = {
        "India": "+91",
        "USA": "+1",
        "UK": "+44",
        "Germany": "+49",
        "France": "+33",
        "Japan": "+81",
        "Singapore": "+65",
        "Australia": "+61",
    }
    code = country_codes.get(region, "+1")
    return f"{code}-{random.randint(1000000000, 9999999999)}"

def seed_database(num_employees=550):
    """
    Seed database with 500+ employees across 12 cities.

    Args:
        num_employees: Number of employees to create (default 550)
    """
    # Remove old database if exists
    if DB_PATH.exists():
        DB_PATH.unlink()
        print(f"Cleared existing database at {DB_PATH}")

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

    # Insert locations
    print("\n[*] Inserting 12 cities...")
    cursor.executemany(
        "INSERT OR IGNORE INTO locations (location_name, latitude, longitude, region) VALUES (?, ?, ?, ?)",
        CITIES
    )
    conn.commit()
    print(f"[OK] Inserted {len(CITIES)} cities")

    # Generate employees
    print(f"\n[*] Generating {num_employees} employees...")
    employees = []
    manager_ids = list(range(1, max(50, num_employees // 10)))  # ~10% managers

    employee_id = 1
    employees_per_city = num_employees // len(CITIES)
    remaining = num_employees % len(CITIES)

    for city_idx, (city, lat, lon, region) in enumerate(CITIES):
        # Allocate employees to this city
        city_count = employees_per_city + (1 if city_idx < remaining else 0)

        for _ in range(city_count):
            # Get names appropriate for region
            first_names = FIRST_NAMES.get(region, FIRST_NAMES["USA"])
            last_names = LAST_NAMES.get(region, LAST_NAMES["USA"])

            first_name = random.choice(first_names)
            last_name = random.choice(last_names)
            name = f"{first_name} {last_name}"

            department = random.choice(DEPARTMENTS)
            gender = random.choice(["Male", "Female"])

            # ~10% have managers
            manager_id = None
            if random.random() < 0.1 and manager_ids and employee_id > 1:
                manager_id = random.choice(manager_ids)
                if manager_id >= employee_id:
                    manager_id = None

            email = generate_email(first_name, last_name)
            phone = generate_phone(region)

            employees.append((
                employee_id,
                name,
                department,
                city,
                gender,
                manager_id,
                email,
                phone
            ))

            employee_id += 1

    # Insert employees in batches
    print(f"[*] Inserting {len(employees)} employees...")
    batch_size = 100
    for i in range(0, len(employees), batch_size):
        batch = employees[i:i + batch_size]
        cursor.executemany(
            """INSERT OR IGNORE INTO employees
               (id, name, department, location, gender, manager_id, email, phone)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
            batch
        )
        conn.commit()
        print(f"  [OK] Inserted {min(i + batch_size, len(employees))}/{len(employees)} employees")

    conn.commit()
    conn.close()

    # Print summary statistics
    print_summary(num_employees)

def print_summary(num_employees):
    """Print summary statistics."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM employees")
    total_employees = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM locations")
    total_locations = cursor.fetchone()[0]

    cursor.execute("SELECT location, COUNT(*) as count FROM employees GROUP BY location ORDER BY count DESC")
    employees_by_city = cursor.fetchall()

    cursor.execute("SELECT department, COUNT(*) as count FROM employees GROUP BY department ORDER BY count DESC")
    employees_by_dept = cursor.fetchall()

    cursor.execute("SELECT gender, COUNT(*) as count FROM employees GROUP BY gender")
    employees_by_gender = cursor.fetchone()

    cursor.execute("SELECT COUNT(*) FROM employees WHERE gender = 'Male'")
    male_count = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM employees WHERE gender = 'Female'")
    female_count = cursor.fetchone()[0]

    conn.close()

    print("\n" + "=" * 80)
    print("DATABASE SEEDING SUMMARY")
    print("=" * 80)
    print(f"\n[*] Overall Statistics:")
    print(f"   Total Employees: {total_employees}")
    print(f"   Total Cities:    {total_locations}")
    print(f"   Male:            {male_count} ({100*male_count/total_employees:.1f}%)")
    print(f"   Female:          {female_count} ({100*female_count/total_employees:.1f}%)")

    print(f"\n[*] Employees by City:")
    for city, count in employees_by_city:
        print(f"   {city:<20} {count:4d} employees")

    print(f"\n[*] Employees by Department:")
    for dept, count in employees_by_dept:
        print(f"   {dept:<20} {count:4d} employees")

    print(f"\n[OK] Database ready at: {DB_PATH}")
    print("=" * 80 + "\n")

if __name__ == "__main__":
    seed_database(550)
