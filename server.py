from datetime import datetime, date
from typing import Dict, List, Optional
from mcp.server.fastmcp import FastMCP

from HRMS.employee_manager import EmployeeCreate, EmployeeManager
from HRMS.leave_manager import LeaveManager
from HRMS.meeting_manager import MeetingManager
from HRMS.schemas import TicketCreate, MeetingCreate, LeaveApplyRequest
from HRMS.ticket_manager import TicketManager
from emails import EmailSender
from utils import seed_services
import os

server = FastMCP("HRMS")

employee_manager = EmployeeManager()
leave_manager = LeaveManager()
meeting_manager = MeetingManager(employee_manager.employees)
ticket_manager = TicketManager()

seed_services(
    employee_manager,
    leave_manager,
    meeting_manager,
    ticket_manager,
)

email_sender = EmailSender(
        smtp_server="smtp.gmail.com",
        port=587,
        username=os.getenv("CB_EMAIL"),
        password=os.getenv("CB_PASSWORD"),
        use_tls=True
    )

@server.tool()
def add_employee(
    emp_name: str,
    email: str,
    manager_id: Optional[str] = None,
) -> str:
    """Add a new employee to the HRMS."""
    emp = EmployeeCreate(
        name=emp_name,
        emp_id=employee_manager.get_next_emp_id(),
        email=email,
        manager_id=manager_id or None,
    )
    employee_manager.add_employee(emp)
    return f"Employee {emp_name} added successfully with ID {emp.emp_id}."

@server.tool()
def get_leave_balance(emp_id: str) -> str:
    """Check remaining leave balance for an employee."""
    return leave_manager.get_leave_balance(emp_id)

@server.tool()
def apply_leave(emp_id: str, leave_dates: List[date]) -> str:
    """Apply for leave for an employee on specific dates."""
    req = LeaveApplyRequest(emp_id=emp_id, leave_dates=leave_dates)
    return leave_manager.apply_leave(req)


@server.tool()
def get_employee_details(name: str) -> Dict[str, str]:
    """Find an employee by name and return their details."""
    matches = employee_manager.search_employee_by_name(name)

    if not matches:
        raise ValueError(f"No employee found matching {name}")

    # Adjust this line if search_employee_by_name returns
    # a tuple or a different result structure.
    emp_id = matches[0]
    return employee_manager.get_employee_details(emp_id=emp_id)
@server.tool()
def send_email(subject:str,body:str,emails:List[str]):
    email_sender.send_email(
        subject=subject,
        body=body,
        to_emails=emails,
        from_email=email_sender.username
    )
    return f"Email sent successfully to {', '.join(emails)}."

@server.tool()
def create_ticket(emp_id:str,item:str,reason:str):
    ticket_req = TicketCreate(
        emp_id=emp_id,
        item=item,
        reason=reason
    )
    return ticket_manager.create_ticket(ticket_req)

@server.tool()
def schedule_meeting(
    emp_id: str,
    meeting_dt: datetime,
    topic: str
) -> str:
    """Schedule a meeting with the employee's assigned manager."""

    req = MeetingCreate(
        emp_id=emp_id,
        meeting_dt=meeting_dt,
        topic=topic
    )

    return meeting_manager.schedule_meeting(req)


@server.prompt("onboard new employee")
def onboard_new_employee(employee_name:str,manager_name:str):
    return f"""
    Onboard new employee with following details:
    - Name : {employee_name}
    - Manager Name : {manager_name}
    - Steps to follow:
     - Add the employee to HRMS system
     - Send employee with welcome onboarding email and also their login information
     - Notify manager about new employee
     - Raise ticket for new leptop,id_card and other necessary equipments
     - Schedule Meeting between new employee and manager



"""


if __name__ == "__main__":
    server.run(transport="stdio")
