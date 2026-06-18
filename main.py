import json
from pathlib import Path
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Leave Management Server")

DATA_FILE = Path(__file__).parent / "employees.json"


def load_employees():
    with open(DATA_FILE, "r") as file:
        return json.load(file)


def save_employees(employees):
    with open(DATA_FILE, "w") as file:
        json.dump(employees, file, indent=2)


employees = load_employees()


def find_employee(identifier: str):
    """Find employee by ID or name, case-insensitive."""
    identifier = identifier.strip().lower()

    for employee_id, employee in employees.items():
        if employee_id.lower() == identifier:
            return employee_id, employee

        if employee["name"].lower() == identifier:
            return employee_id, employee

    return None, None


@mcp.tool()
def get_leave_balance(employee_identifier: str) -> str:
    """Check how many leave days an employee has left. Accepts employee ID or name."""
    employee_id, employee = find_employee(employee_identifier)

    if not employee:
        return f"Employee '{employee_identifier}' was not found."

    return f"{employee['name']} ({employee_id}) has {employee['leave_balance']} leave days left."


@mcp.tool()
def get_leave_history(employee_identifier: str) -> str:
    """Check leave dates already taken by an employee. Accepts employee ID or name."""
    employee_id, employee = find_employee(employee_identifier)

    if not employee:
        return f"Employee '{employee_identifier}' was not found."

    if not employee["leave_history"]:
        return f"{employee['name']} ({employee_id}) has not taken any leave yet."

    return f"{employee['name']} ({employee_id}) took leave on: {', '.join(employee['leave_history'])}."


@mcp.tool()
def apply_leave(employee_identifier: str, leave_date: str) -> str:
    """Apply leave for an employee on a specific date."""

    employee_id, employee = find_employee(employee_identifier)

    if not employee:
        return f"Employee '{employee_identifier}' was not found."

    if employee["leave_balance"] <= 0:
        return (
            f"{employee['name']} ({employee_id}) has no leave balance remaining."
        )

    if leave_date in employee["leave_history"]:
        return (
            f"{employee['name']} ({employee_id}) already has leave recorded on {leave_date}."
        )

    employee["leave_balance"] -= 1
    employee["leave_history"].append(leave_date)

    save_employees(employees)

    return (
        f"Leave approved for {employee['name']} ({employee_id}) on {leave_date}. "
        f"Remaining balance: {employee['leave_balance']} days."
    )

@mcp.tool()
def employee_details(employee_identifier: str) -> str:
    """Get employee details including department and leave balance."""

    employee_id, employee = find_employee(employee_identifier)

    if not employee:
        return f"Employee '{employee_identifier}' was not found."

    return (
        f"Employee ID: {employee_id}\n"
        f"Name: {employee['name']}\n"
        f"Department: {employee['department']}\n"
        f"Leave Balance: {employee['leave_balance']}"
    )

@mcp.tool()
def list_employees() -> str:
    """List all employees available in the leave management system."""

    return "\n".join(
        f"{employee_id}: {employee['name']} - {employee['department']} - {employee['leave_balance']} days"
        for employee_id, employee in employees.items()
    )

if __name__ == "__main__":
    mcp.run()