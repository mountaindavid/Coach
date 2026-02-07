from pydantic import BaseModel

class ProblemCreate(BaseModel):
    problem_title: str
    problem_text: str

class ProblemWithExplanation(BaseModel):
    problem_title: str
    content: str

class ProblemList(BaseModel):
    problems: list[str]