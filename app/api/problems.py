from fastapi import APIRouter, Depends
from app.pydantic_schemas.schemas import ProblemCreate, ProblemWithExplanation, ProblemList
from app.models.models import Problem, Explanation
from sqlalchemy.orm import Session
from app.database import get_db


router = APIRouter()


@router.post("/create")
def create_problem(problem: ProblemCreate, db: Session = Depends(get_db)):
    #service logic here
    return {"message": "Problem created successfully"}


@router.get("")
def get_all_problems(db: Session = Depends(get_db)):
    #service logic here
    return {"message": "Problems fetched successfully"}


@router.get("/{problem_id}")
def get_problem(problem_id: int, db: Session = Depends(get_db)):
    #service logic here
    return {"message": "Problem fetched successfully"}