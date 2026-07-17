from datetime import datetime

from fastapi import APIRouter, Depends, Request, status
from sqlalchemy.orm import Session

from database import get_db
from schemas import StudentCreate, StudentUpdate, StudentResponse
from services.student_service import (
    get_all_students,
    get_student_by_id,
    create_student,
    update_student
)

router = APIRouter(prefix="/students", tags=["Students"])


@router.get("")
def get_students(
    request: Request,
    keyword: str | None = None,
    class_id: int | None = None,
    db: Session = Depends(get_db)
):
    students = get_all_students(db, keyword, class_id)

    return {
        "statusCode": 200,
        "message": "Get student list successfully",
        "data": students,
        "error": None,
        "timestamp": datetime.utcnow(),
        "path": request.url.path
    }


@router.get("/{student_id}")
def get_student(
    student_id: int,
    request: Request,
    db: Session = Depends(get_db)
):
    student = get_student_by_id(student_id, db)

    return {
        "statusCode": 200,
        "message": "Get student successfully",
        "data": student,
        "error": None,
        "timestamp": datetime.utcnow(),
        "path": request.url.path
    }


@router.post("", status_code=status.HTTP_201_CREATED)
def add_student(
    data: StudentCreate,
    request: Request,
    db: Session = Depends(get_db)
):
    student = create_student(data, db)

    return {
        "statusCode": 201,
        "message": "Create student successfully",
        "data": student,
        "error": None,
        "timestamp": datetime.utcnow(),
        "path": request.url.path
    }


@router.put("/{student_id}")
def edit_student(
    student_id: int,
    data: StudentUpdate,
    request: Request,
    db: Session = Depends(get_db)
):
    student = update_student(student_id, data, db)

    return {
        "statusCode": 200,
        "message": "Update student successfully",
        "data": student,
        "error": None,
        "timestamp": datetime.utcnow(),
        "path": request.url.path
    }