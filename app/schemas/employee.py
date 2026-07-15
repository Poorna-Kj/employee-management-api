from datetime import date
from enum import Enum
from typing import List, Optional

from pydantic import EmailStr
from sqlmodel import SQLModel, Field


# --------------------------------------------------
# Employee Status Enum
# --------------------------------------------------
class EmployeeStatus(str, Enum):
    ACTIVE = "Active"
    INACTIVE = "Inactive"

class EmployeeCreate(SQLModel):
    status: EmployeeStatus = EmployeeStatus.ACTIVE
# --------------------------------------------------
# Create Employee Request
# --------------------------------------------------
class EmployeeCreate(SQLModel):
    employee_code: str = Field(
        min_length=3,
        max_length=20,
        description="Unique employee code"
    )

    name: str = Field(
        min_length=2,
        max_length=100
    )

    email: EmailStr

    department: str = Field(
        max_length=100
    )

    designation: str = Field(
        max_length=100
    )

    salary: float = Field(
        gt=0,
        description="Employee salary"
    )

    date_of_joining: date

    status: EmployeeStatus = EmployeeStatus.ACTIVE


# --------------------------------------------------
# Update Employee Request
# --------------------------------------------------
class EmployeeUpdate(SQLModel):
    name: Optional[str] = Field(
        default=None,
        min_length=2,
        max_length=100
    )

    email: Optional[EmailStr] = None

    department: Optional[str] = None

    designation: Optional[str] = None

    salary: Optional[float] = Field(
        default=None,
        gt=0
    )

    date_of_joining: Optional[date] = None

    status: Optional[EmployeeStatus] = None


# --------------------------------------------------
# Employee Response
# --------------------------------------------------
class EmployeeResponse(SQLModel):
    id: int
    employee_code: str
    name: str
    email: EmailStr
    department: str
    designation: str
    salary: float
    date_of_joining: date
    status: EmployeeStatus

    model_config = {
        "from_attributes": True
    }


# --------------------------------------------------
# Employee List Response
# --------------------------------------------------
class EmployeeListResponse(SQLModel):
    total_records: int
    page: int
    page_size: int
    total_pages: int
    employees: List[EmployeeResponse]