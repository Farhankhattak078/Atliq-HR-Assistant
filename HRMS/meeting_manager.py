
from typing import List, Dict
from datetime import datetime

from HRMS.schemas import MeetingCreate, MeetingCancelRequest


class MeetingManager:
    def __init__(self, employees: Dict[str, Dict[str, str]]):
        # Employee records indexed by employee ID
        self.employees = employees

        # Store each meeting only once
        self.meetings: List[Dict] = []

    def schedule_meeting(self, req: MeetingCreate) -> str:
        emp_id = req.emp_id
        dt_str = req.meeting_dt.isoformat()

        # 1. Validate employee
        employee = self.employees.get(emp_id)
        if not employee:
            raise ValueError(f"Employee {emp_id} does not exist.")

        # 2. Retrieve assigned manager
        manager_id = employee.get("manager_id")
        if not manager_id:
            raise ValueError(
                f"Employee {emp_id} does not have an assigned manager."
            )

        # 3. Validate manager
        if manager_id not in self.employees:
            raise ValueError(
                f"Manager {manager_id} does not exist."
            )

        # 4. Check meeting conflicts for both participants
        for meeting in self.meetings:
            if meeting["date"] == dt_str:
                participants = {
                    meeting["emp_id"],
                    meeting["manager_id"]
                }

                if emp_id in participants or manager_id in participants:
                    raise ValueError(
                        f"Meeting conflict: employee {emp_id} "
                        f"or manager {manager_id} already has a "
                        f"meeting at {dt_str}."
                    )

        # 5. Save meeting
        meeting = {
            "emp_id": emp_id,
            "manager_id": manager_id,
            "date": dt_str,
            "topic": req.topic
        }

        self.meetings.append(meeting)

        return (
            f"Meeting scheduled successfully between employee "
            f"{emp_id} and manager {manager_id} on {dt_str} "
            f"about '{req.topic}'."
        )

    def get_meetings(self, employee_id: str) -> List[Dict]:
        # Return meetings where this employee is either participant
        return sorted(
            [
                meeting for meeting in self.meetings
                if employee_id in (
                    meeting["emp_id"],
                    meeting["manager_id"]
                )
            ],
            key=lambda meeting: meeting["date"]
        )

    def cancel_meeting(self, req: MeetingCancelRequest) -> str:
        dt_str = req.meeting_dt.isoformat()

        original_count = len(self.meetings)

        self.meetings = [
            meeting for meeting in self.meetings
            if not (
                meeting["emp_id"] == req.emp_id
                and meeting["date"] == dt_str
                and (
                    req.topic is None
                    or meeting["topic"] == req.topic
                )
            )
        ]

        if len(self.meetings) == original_count:
            raise ValueError("No matching meeting to cancel.")

        return (
            f"Canceled meeting for employee {req.emp_id} "
            f"on {dt_str}."
        )
