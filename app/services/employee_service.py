from typing import Optional

from fastapi import HTTPException, status
from sqlmodel import Session

from app.models.employee import Employee
from app.repositories.employee_repository import EmployeeRepository
from app.schemas.employee import EmployeeCreate, EmployeeUpdate


class EmployeeService:

    @staticmethod
    def create_employee(
        session: Session,
        employee_data: EmployeeCreate
    ) -> Employee:

        # Check duplicate employee code
        employee = EmployeeRepository.get_employee_by_employee_code(
            session,
            employee_data.employee_code
        )

        if employee:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Employee code already exists."
            )

        # Check duplicate email
        employee = EmployeeRepository.get_employee_by_email(
            session,
            employee_data.email
        )

        if employee:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already exists."
            )

        return EmployeeRepository.create_employee(
            session,
            employee_data
        )

    @staticmethod
    def get_employee_by_id(
        session: Session,
        employee_id: int
    ) -> Employee:

        employee = EmployeeRepository.get_employee_by_id(
            session,
            employee_id
        )

        if not employee:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Employee not found."
            )

        return employee

    @staticmethod
    def get_all_employees(
        session: Session
    ):

        return EmployeeRepository.get_all_employees(session)

    @staticmethod
    def update_employee(
        session: Session,
        employee_id: int,
        employee_data: EmployeeUpdate
    ) -> Employee:

        employee = EmployeeRepository.get_employee_by_id(
            session,
            employee_id
        )

        if not employee:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Employee not found."
            )

        # Validate email uniqueness
        if employee_data.email:

            existing_employee = EmployeeRepository.get_employee_by_email(
                session,
                employee_data.email
            )

            if existing_employee and existing_employee.id != employee.id:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Email already exists."
                )

        return EmployeeRepository.update_employee(
            session,
            employee,
            employee_data
        )

    @staticmethod
    def soft_delete_employee(
        session: Session,
        employee_id: int
    ):

        employee = EmployeeRepository.get_employee_by_id(
            session,
            employee_id
        )

        if not employee:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Employee not found."
            )

        EmployeeRepository.soft_delete_employee(
            session,
            employee
        )

        return {
            "message": "Employee deleted successfully."
        }

    @staticmethod
    def search_employees(
        session: Session,
        name: Optional[str] = None,
        department: Optional[str] = None,
        designation: Optional[str] = None,
        status: Optional[str] = None
    ):

        return EmployeeRepository.search_employees(
            session=session,
            name=name,
            department=department,
            designation=designation,
            status=status
        )