from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
import json
import os
import uuid

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

FILE_NAME = "student.json"

class StudentCreate(BaseModel):
    name: str
    age: int
    qualification: str
    grade: str

class Student(BaseModel):
    id: str
    name: str
    age: int
    qualification: str
    grade: str

class BulkStudent(BaseModel):
    students: List[StudentCreate]

if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w") as file:
        json.dump([], file)

@app.post("/register")
def register_student(student: StudentCreate):

    with open(FILE_NAME, "r") as file:
        students = json.load(file)

    new_student = {
        "id": uuid.uuid4().hex[:8],
        "name": student.name,
        "age": student.age,
        "qualification": student.qualification,
        "grade": student.grade
    }

    students.append(new_student)

    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)

    return {
        "message": "Student Registered Successfully",
        "student": new_student
    }

@app.get("/students", response_model=List[Student])
def get_students():

    with open(FILE_NAME, "r") as file:
        students = json.load(file)

    return students

@app.get("/student/{student_id}", response_model=Student)
def get_student(student_id: str):

    with open(FILE_NAME, "r") as file:
        students = json.load(file)

    for student in students:

        if student["id"] == student_id:
            return student

    return {"message": "Student Not Found"}

@app.put("/student/{student_id}")
def update_student(student_id: str, updated_student: StudentCreate):

    with open(FILE_NAME, "r") as file:
        students = json.load(file)

    for student in students:

        if student["id"] == student_id:

            student["name"] = updated_student.name
            student["age"] = updated_student.age
            student["qualification"] = updated_student.qualification
            student["grade"] = updated_student.grade

            with open(FILE_NAME, "w") as file:
                json.dump(students, file, indent=4)

            return {
                "message": "Student Updated Successfully",
                "student": student
            }

    return {
        "message": "Student Not Found"
    }

@app.patch("/student/{student_id}")
def patch_student(student_id: str, updated_data: dict):

    with open(FILE_NAME, "r") as file:
        students = json.load(file)

    for student in students:

        if student["id"] == student_id:

            for key, value in updated_data.items():
                student[key] = value

            with open(FILE_NAME, "w") as file:
                json.dump(students, file, indent=4)

            return {
                "message": "Student Updated Successfully",
                "student": student
            }

    return {
        "message": "Student Not Found"
    }

@app.delete("/student/{student_id}")
def delete_student(student_id: str ):

    with open(FILE_NAME, "r") as file:
        students = json.load(file)

    for student in students:

        if student["id"] == student_id:

            students.remove(student)

            with open(FILE_NAME, "w") as file:
                json.dump(students, file, indent=4)

            return {
                "message": "Student Deleted Successfully"
            }

    return {
        "message": "Student Not Found"
    }