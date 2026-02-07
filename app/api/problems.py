from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database import get_db
from app.pydantic_schemas import ProblemCreate, ProblemWithExplanation, ProblemList
from app.services import create_problem_svc

router = APIRouter()


@router.post("/create", response_model=ProblemWithExplanation)
def create_problem(problem: ProblemCreate, db: Session = Depends(get_db)) -> ProblemWithExplanation:
    try:
        result = create_problem_svc(db, problem)
        return ProblemWithExplanation(problem_title=result.title, content="")
    except IntegrityError:
        raise HTTPException(status_code=409, detail="Problem already exists")
    except Exception:
        raise HTTPException(status_code=500, detail="Failed to create problem")

@router.get("", response_model=ProblemList)
def get_all_problems(db: Session = Depends(get_db)):
    #service logic here
    pass

@router.get("/{problem_id}", response_model=ProblemWithExplanation)
def get_problem(problem_id: int, db: Session = Depends(get_db)):
    #service logic here
    pass