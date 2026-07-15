from typing import Optional

from sqlmodel import Session, select

from app.models.employee import Employee
from app.schemas.employee import EmployeeCreate, EmployeeUpdate


class EmployeeRepository:

    @staticmethod
    def create_employee(
        session: Session,
        employee_data: EmployeeCreate
    ) -> Employee:

        employee = Employee.model_validate(employee_data)

        session.add(employee)
        session.commit()
        session.refresh(employee)

        return employee

    @staticmethod
    def get_employee_by_id(
        session: Session,
        employee_id: int
    ) -> Optional[Employee]:

        statement = (
            select(Employee)
            .where(
                Employee.id == employee_id,
                Employee.is_deleted == False
            )
        )

        return session.exec(statement).first()

    @staticmethod
    def get_employee_by_email(
        session: Session,
        email: str
    ) -> Optional[Employee]:

        statement = (
            select(Employee)
            .where(
                Employee.email == email,
                Employee.is_deleted == False
            )
        )

        return session.exec(statement).first()

    @staticmethod
    def get_employee_by_employee_code(
        session: Session,
        employee_code: str
    ) -> Optional[Employee]:

        statement = (
            select(Employee)
            .where(
                Employee.employee_code == employee_code,
                Employee.is_deleted == False
            )
        )

        return session.exec(statement).first()

    @staticmethod
    def get_all_employees(session: Session):

        statement = (
            select(Employee)
            .where(Employee.is_deleted == False)
            .order_by(Employee.id)
        )

        return session.exec(statement).all()

    @staticmethod
    def update_employee(
        session: Session,
        employee: Employee,
        employee_data: EmployeeUpdate
    ) -> Employee:

        update_data = employee_data.model_dump(exclude_unset=True)

        for key, value in update_data.items():
            setattr(employee, key, value)

        session.add(employee)
        session.commit()
        session.refresh(employee)

        return employee

    @staticmethod
    def soft_delete_employee(
        session: Session,
        employee: Employee
    ) -> None:

        employee.is_deleted = True

        session.add(employee)
        session.commit()

    @staticmethod
    def search_employees(
        session: Session,
        name: Optional[str] = None,
        department: Optional[str] = None,
        designation: Optional[str] = None,
        status: Optional[str] = None
    ):

        statement = (
            select(Employee)
            .where(Employee.is_deleted == False)
        )

        if name:
            statement = statement.where(Employee.name.ilike(f"%{name}%"))

        if department:
            statement = statement.where(Employee.department == department)

        if designation:
            statement = statement.where(Employee.designation == designation)

        if status:
            statement = statement.where(Employee.status == status)

        return session.exec(statement).all()