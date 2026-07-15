from enum import Enum
from app.enums.employee_status import EmployeeStatus


class EmployeeStatus(str, Enum):
    ACTIVE = "Active"
    INACTIVE = "Inactive"