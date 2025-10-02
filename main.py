from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

class Student(BaseModel):
    id: int
    name: str
    age: int

students_db: List[Student] = []

@app.post("/students")
async def create_student(student: Student):
    students_db.append(student)
    return {"message": "Student created", "student": student}

@app.get("/students")
async def get_students():
    return students_db
