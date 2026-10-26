from collections import defaultdict
from typing import Dict

from HRMS.schemas import LeaveApplyRequest

from collections import defaultdict
from typing import Dict
from HRMS.schemas import LeaveApplyRequest


class LeaveManager:
    def __init__(self):
        self.employee_leaves: Dict[str, Dict] = defaultdict(
            lambda: {"balance": 20, "history": []}
        )

    def get_leave_balance(self, employee_id: str) -> str:
        data = self.employee_leaves[employee_id]
        return f"{employee_id} has {data['balance']} leave days remaining."

    def apply_leave(self, req: LeaveApplyRequest) -> str:
        employee_id = req.emp_id
        requested = len(req.leave_dates)
        available = self.employee_leaves[employee_id]["balance"]
        if available < requested:
            return f"Insufficient leave balance: requested {requested}, available {available}."

        self.employee_leaves[employee_id]["balance"] -= requested
        next_req_id = len(self.employee_leaves[employee_id]["history"]) + 1

        for d in req.leave_dates:
            self.employee_leaves[employee_id]["history"].append({
                "history_id": len(self.employee_leaves[employee_id]["history"]) + 1,
                "emp_id": employee_id,
                "leave_date": d,
                "request_id": next_req_id,
            })
        return (
            f"Leave applied for {requested} day(s). Remaining balance: "
            f"{self.employee_leaves[employee_id]['balance']}"
        )

    def get_leave_history(self, employee_id: str) -> str:
        hist = self.employee_leaves[employee_id]["history"]
        if not hist:
            return f"No leave history found for {employee_id}."
        dates = [record["leave_date"].strftime("%B %d, %Y") for record in hist]
        return f"Leave history for {employee_id}: {', '.join(dates)}."

if __name__ == "__main__":
    lm = LeaveManager()
    print(lm.get_leave_history("E004"))