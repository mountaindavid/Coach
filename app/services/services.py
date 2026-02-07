from app.pydantic_schemas import ProblemCreate
from sqlalchemy.orm import Session
from app.models import Problem
from sqlalchemy.exc import IntegrityError

def create_problem_svc(db: Session, problem: ProblemCreate) -> Problem:
    try:
        new_problem = Problem(title=problem.problem_title, text=problem.problem_text)
        db.add(new_problem)
        db.commit()
        db.refresh(new_problem)
        return new_problem
    except IntegrityError:
        db.rollback()
        raise
    except Exception:
        db.rollback()
        raise
