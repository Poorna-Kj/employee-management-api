from typing import Optional

from fastapi import APIRouter, Depends, Query, status
from app.core.dependencies import get_current_user
from sqlmodel import Session

from app.database.db import get_session
from app.schemas.employee import (
    EmployeeCreate,
    EmployeeUpdate,
    EmployeeResponse,
    EmployeeListResponse
)
from app.services.employee_service import EmployeeService

router = APIRouter()


@router.post(
    "/",
    response_model=EmployeeResponse,
    status_code=status.HTTP_201_CREATED
)
def create_employee(
    employee: EmployeeCreate,
    session: Session = Depends(get_session),
    current_user=Depends(get_current_user)
):
    return EmployeeService.create_employee(session, employee)


@router.get(
    "/",
    response_model=EmployeeListResponse
)
def get_all_employees(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    session: Session = Depends(get_session),
    current_user=Depends(get_current_user)
):
    employees = EmployeeService.get_all_employees(session)

    total_records = len(employees)
    total_pages = (total_records + page_size - 1) // page_size

    start = (page - 1) * page_size
    end = start + page_size

    return EmployeeListResponse(
        total_records=total_records,
        page=page,
        page_size=page_size,
        total_pages=total_pages,
        employees=employees[start:end]
    )


@router.get(
    "/search",
    response_model=list[EmployeeResponse]
)
def search_employees(
    name: Optional[str] = None,
    department: Optional[str] = None,
    designation: Optional[str] = None,
    status: Optional[str] = None,
    session: Session = Depends(get_session),
    current_user=Depends(get_current_user)
):
    return EmployeeService.search_employees(
        session=session,
        name=name,
        department=department,
        designation=designation,
        status=status
    )


@router.get(
    "/{employee_id}",
    response_model=EmployeeResponse
)
def get_employee(
    employee_id: int,
    session: Session = Depends(get_session),
    current_user=Depends(get_current_user)
):
    return EmployeeService.get_employee_by_id(
        session,
        employee_id
    )


@router.put(
    "/{employee_id}",
    response_model=EmployeeResponse
)
def update_employee(
    employee_id: int,
    employee: EmployeeUpdate,
    session: Session = Depends(get_session),
    current_user=Depends(get_current_user)
):
    return EmployeeService.update_employee(
        session,
        employee_id,
        employee
    )


@router.delete(
    "/{employee_id}",
    status_code=status.HTTP_200_OK
)
def delete_employee(
    employee_id: int,
    session: Session = Depends(get_session),
    current_user=Depends(get_current_user)
):
    return EmployeeService.soft_delete_employee(
        session,
        employee_id
    )