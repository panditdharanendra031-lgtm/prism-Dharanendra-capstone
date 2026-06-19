"""Database tools for querying employee and location information."""
from typing import Optional
import sys
import sqlite3
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from database import get_employee_by_name, get_location_coords, list_all_employees
from config import DB_PATH


def employee_lookup_tool(employee_name: str) -> dict:
    """
    Query the HR database for employee information.

    Args:
        employee_name: Name of the employee to lookup

    Returns:
        Dictionary with employee details or None if not found
    """
    result = get_employee_by_name(employee_name)
    if result:
        return {
            "status": "success",
            "data": result
        }
    return {
        "status": "not_found",
        "message": f"Employee '{employee_name}' not found in database"
    }


def location_lookup_tool(location_name: str) -> dict:
    """
    Get geographic coordinates for a location.

    Args:
        location_name: Name of the location

    Returns:
        Dictionary with location coordinates or None if not found
    """
    result = get_location_coords(location_name)
    if result:
        return {
            "status": "success",
            "data": result
        }
    return {
        "status": "not_found",
        "message": f"Location '{location_name}' not found in database"
    }


def list_employees_tool() -> dict:
    """
    List all employees in the system.

    Returns:
        Dictionary with all employees
    """
    employees = list_all_employees()
    return {
        "status": "success",
        "count": len(employees),
        "employees": employees
    }


def get_gender_statistics_tool() -> dict:
    """
    Get employee count by gender.

    Returns:
        Dictionary with gender statistics
    """
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        SELECT gender, COUNT(*) as count
        FROM employees
        WHERE gender IS NOT NULL
        GROUP BY gender
    """)
    rows = cursor.fetchall()
    conn.close()

    stats = {}
    total = 0
    for gender, count in rows:
        stats[gender] = count
        total += count

    return {
        "status": "success",
        "statistics": stats,
        "total_employees": total
    }


# Tool definitions for Claude tool use
EMPLOYEE_LOOKUP_SCHEMA = {
    "name": "employee_lookup",
    "description": "Query the HR database to find employee information by name",
    "input_schema": {
        "type": "object",
        "properties": {
            "employee_name": {
                "type": "string",
                "description": "The name of the employee to lookup (supports partial matches)"
            }
        },
        "required": ["employee_name"]
    }
}

LOCATION_LOOKUP_SCHEMA = {
    "name": "location_lookup",
    "description": "Get geographic coordinates and region information for a location",
    "input_schema": {
        "type": "object",
        "properties": {
            "location_name": {
                "type": "string",
                "description": "The name of the location to lookup"
            }
        },
        "required": ["location_name"]
    }
}

LIST_EMPLOYEES_SCHEMA = {
    "name": "list_employees",
    "description": "List all employees in the system",
    "input_schema": {
        "type": "object",
        "properties": {}
    }
}
