
from typing import Dict, List, Optional
from datetime import date, datetime, timedelta
import random

from HRMS.employee_manager import EmployeeManager
from HRMS.leave_manager import LeaveManager
from HRMS.meeting_manager import MeetingManager
from HRMS.ticket_manager import TicketManager


def seed_services(
    employee_manager: EmployeeManager,
    leave_manager: LeaveManager,
    meeting_manager: MeetingManager,
    ticket_manager: TicketManager,
) -> Dict[str, int]:
    """
    Seed all service managers with coherent dummy data.

    Modifies the supplied service instances in place and returns
    counts of the generated records.
    """

    # ---------------------------------------------------------
    # 1. Employee data
    # ---------------------------------------------------------
    employees_data = [
        # Leadership
        {
            "emp_id": "E001",
            "name": "Sarah Johnson",
            "manager_id": None,
            "email": "sarah.johnson@atliq.com",
        },
        {
            "emp_id": "E002",
            "name": "Michael Chen",
            "manager_id": None,
            "email": "michael.chen@atliq.com",
        },

        # Engineering team under Sarah
        {
            "emp_id": "E003",
            "name": "David Wilson",
            "manager_id": "E001",
            "email": "david.wilson@atliq.com",
        },
        {
            "emp_id": "E004",
            "name": "Tony Sharma",
            "manager_id": "E003",
            "email": "tony.sharma@atliq.com",
        },
        {
            "emp_id": "E005",
            "name": "James Rodriguez",
            "manager_id": "E003",
            "email": "james.rodriguez@atliq.com",
        },

        # Product team under Michael
        {
            "emp_id": "E006",
            "name": "Emily Kim",
            "manager_id": "E002",
            "email": "emily.kim@atliq.com",
        },
        {
            "emp_id": "E007",
            "name": "Carlos Mendez",
            "manager_id": "E006",
            "email": "carlos.mendez@atliq.com",
        },
        {
            "emp_id": "E008",
            "name": "Lisa Wong",
            "manager_id": "E006",
            "email": "lisa.wong@atliq.com",
        },
    ]

    # Populate employees and manager relationships.
    for employee in employees_data:
        emp_id = employee["emp_id"]

        employee_manager.employees[emp_id] = employee
        employee_manager.manager_map[emp_id] = employee["manager_id"]

    # ---------------------------------------------------------
    # 2. Leave data
    # ---------------------------------------------------------
    current_date = date.today()
    request_id_counter = 1

    for employee in employees_data:
        emp_id = employee["emp_id"]

        # Initialize or update the employee's leave balance.
        leave_manager.employee_leaves[emp_id]["balance"] = random.randint(
            5, 20
        )

        # Generate leave history.
        num_leaves = random.randint(1, 5)

        for _ in range(num_leaves):
            days_ago = random.randint(1, 90)
            leave_date = current_date - timedelta(days=days_ago)

            history_entry = {
                "history_id": (
                    len(leave_manager.employee_leaves[emp_id]["history"]) + 1
                ),
                "emp_id": emp_id,
                "leave_date": leave_date,
                "request_id": request_id_counter,
            }

            leave_manager.employee_leaves[emp_id]["history"].append(
                history_entry
            )

            # Occasionally generate consecutive leave days.
            if random.random() > 0.7:
                additional_days = random.randint(2, 5)

                for day_offset in range(1, additional_days):
                    consecutive_date = leave_date + timedelta(
                        days=day_offset
                    )

                    consecutive_entry = {
                        "history_id": (
                            len(
                                leave_manager.employee_leaves[emp_id]["history"]
                            )
                            + 1
                        ),
                        "emp_id": emp_id,
                        "leave_date": consecutive_date,
                        "request_id": request_id_counter,
                    }

                    leave_manager.employee_leaves[emp_id]["history"].append(
                        consecutive_entry
                    )

            request_id_counter += 1

    # ---------------------------------------------------------
    # 3. Meeting data
    # ---------------------------------------------------------
    meeting_types = [
        "Team Sync",
        "Project Review",
        "Client Meeting",
        "1:1",
        "Planning",
    ]

    meeting_locations = [
        "Conference Room A",
        "Conference Room B",
        "Zoom",
        "MS Teams",
        "Cafeteria",
    ]

    # MeetingManager uses a LIST of meeting dictionaries.
    # Do not use meeting_manager.meetings[emp_id].append(...).
    for employee in employees_data:
        emp_id = employee["emp_id"]
        manager_id = employee["manager_id"]

        num_meetings = random.randint(2, 6)

        for _ in range(num_meetings):
            meeting_date = current_date + timedelta(
                days=random.randint(0, 10)
            )
            meeting_hour = random.randint(9, 16)

            meeting_dt = datetime.combine(
                meeting_date,
                datetime.min.time(),
            ).replace(hour=meeting_hour)

            # Keep both the new manager fields and the descriptive
            # fields used by the original seed data.
            meeting = {
                "emp_id": emp_id,
                "manager_id": manager_id,
                "meeting_dt": meeting_dt.isoformat(),
                "topic": random.choice(meeting_types),
                "location": random.choice(meeting_locations),
                "attendees": [],
            }

            potential_attendees = [
                other["emp_id"]
                for other in employees_data
                if other["emp_id"] != emp_id
            ]

            num_attendees = min(
                random.randint(1, 3),
                len(potential_attendees),
            )

            meeting["attendees"] = random.sample(
                potential_attendees,
                num_attendees,
            )

            meeting_manager.meetings.append(meeting)

    # ---------------------------------------------------------
    # 4. Ticket data
    # ---------------------------------------------------------
    ticket_items = [
        "Laptop",
        "Monitor",
        "Keyboard",
        "Mouse",
        "Headset",
        "Office Chair",
        "Software License",
    ]

    ticket_reasons = [
        "New hire setup",
        "Replacement for broken item",
        "Upgrade request",
        "Project requirement",
        "Ergonomic needs",
    ]

    num_tickets = random.randint(8, 15)

    for _ in range(num_tickets):
        employee = random.choice(employees_data)

        ticket = {
            "ticket_id": str(ticket_manager._next_id),
            "emp_id": employee["emp_id"],
            "item": random.choice(ticket_items),
            "reason": random.choice(ticket_reasons),
            "status": random.choice(
                ["Open", "In Progress", "Closed"]
            ),
        }

        ticket_manager.tickets.append(ticket)
        ticket_manager._next_id += 1

    # ---------------------------------------------------------
    # 5. Return summary
    # ---------------------------------------------------------
    return {
        "employees": len(employee_manager.employees),
        "leave_records": sum(
            len(data["history"])
            for data in leave_manager.employee_leaves.values()
        ),
        "meetings": len(meeting_manager.meetings),
        "tickets": len(ticket_manager.tickets),
    }


# -------------------------------------------------------------
# Run this file directly to test the seed data.
# -------------------------------------------------------------
if __name__ == "__main__":
    employee_manager = EmployeeManager()
    leave_manager = LeaveManager()

    # This constructor assumes MeetingManager accepts an
    # EmployeeManager instance. See the note below if it differs.
    meeting_manager = MeetingManager(
        employee_manager=employee_manager
    )

    ticket_manager = TicketManager()

    result = seed_services(
        employee_manager,
        leave_manager,
        meeting_manager,
        ticket_manager,
    )

    print(f"Seeded {result['employees']} employees")
    print(f"Seeded {result['leave_records']} leave records")
    print(f"Seeded {result['meetings']} meetings")
    print(f"Seeded {result['tickets']} tickets")

    print("\nLeave history for E004:")
    print(leave_manager.get_leave_history("E004"))
