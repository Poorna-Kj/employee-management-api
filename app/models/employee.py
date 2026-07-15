from datetime import date
from enum import Enum
from typing import Optional

from sqlmodel import SQLModel, Field


class EmployeeStatus(str, Enum):
    ACTIVE = "Active"
    INACTIVE = "Inactive"


class Employee(SQLModel, table=True):
    __tablename__ = "employees"

    id: Optional[int] = Field(default=None, primary_key=True)

    employee_code: str = Field(index=True, unique=True)

    name: str

    email: str = Field(index=True, unique=True)

    department: str

    designation: str

    salary: float

    date_of_joining: date

    status: EmployeeStatus = Field(default=EmployeeStatus.ACTIVE)

    is_deleted: bool = Field(default=False)