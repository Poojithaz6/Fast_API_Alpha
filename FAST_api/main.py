from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

@app.get("/") #endpoint which gives the direct op upon access
def home():
    return {"message": "Welcome to SRM"}

@app.get("/students") # upon call returns list of students
def get_students():
    return [
        {"id": 1, "name": "Poojitha"},
        {"id": 2, "name": "Rahul"}
    ]

@app.get("/students/{student_id}") #path parameter
def get_student(student_id: int): #pydantic valid inp check
    return {"student_id": student_id}

class Student(BaseModel):#pydantic
    name: str
    age: int

@app.post("/students")
def create_student(student: Student, dept:str, active:bool=True,year:int=None ):
    return {
        'student': student,
        'dept':dept
        'active':active,
        'year':year
    }


