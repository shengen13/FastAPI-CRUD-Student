from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
import json
import os

app = FastAPI()

FILE_NAME = "student.json"

class Student(BaseModel):
    id: int
    name: str
    age: int
    qualification: str
    grade: str

class BulkStudent(BaseModel):
    students: List[Student]

if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w") as file:
        json.dump([], file)

@app.post("/register")
def register_student(data: BulkStudent):
    with open(FILE_NAME, "r") as file:
        students = json.load(file)

    duplicate = []

    for student in data.students:
        found = False

        for s in students:
            if s["id"] == student.id:
                found = True
                duplicate.append(student.id)
                break

        if not found:
            students.append(student.model_dump())

    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)

    return {
        "message": "Students Registered Successfully",
        "duplicate_ids": duplicate,
        "students": data.students
    }

@app.get("/students", response_model=List[Student])
def get_students():
    with open(FILE_NAME, "r") as file:
        students = json.load(file)
    return students

@app.get("/student/{student_id}", response_model=Student)
def get_student(student_id: int):
    with open(FILE_NAME, "r") as file:
        students = json.load(file)

    for student in students:
        if student["id"] == student_id:
            return student

    return {"message": "Student Not Found"}

@app.put("/student/{student_id}")
def update_student(student_id: int, updated_student: Student):
    with open(FILE_NAME, "r") as file:
        students = json.load(file)

    for i in range(len(students)):
        if students[i]["id"] == student_id:
            students[i] = updated_student.model_dump()

            with open(FILE_NAME, "w") as file:
                json.dump(students, file, indent=4)

            return {
                "message": "Student Updated Successfully",
                "student": updated_student
            }

    return {"message": "Student Not Found"}

@app.patch("/student/{student_id}")
def patch_student(student_id: int, updated_data: dict):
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

    return {"message": "Student Not Found"}

@app.delete("/student/{student_id}")
def delete_student(student_id: int):
    with open(FILE_NAME, "r") as file:
        students = json.load(file)

    for student in students:
        if student["id"] == student_id:
            students.remove(student)

            with open(FILE_NAME, "w") as file:
                json.dump(students, file, indent=4)

            return {"message": "Student Deleted Successfully"}

    return {"message": "Student Not Found"}