from fastapi import FastAPI,Depends,HTTPException
from database import engine
from models import Base
from schemas import StudentCreate
from database import create_session 
from models import Student

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "hello world"}

Base.metadata.create_all(engine)

@app.post("/students")
def create_student(student: StudentCreate, db = Depends(create_session)):
    new_student = Student(**student.dict())
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    
    return new_student

#read for all student
@app.get("/students")
def read_students(db = Depends(create_session)):
    result = db.query(Student).all()
   #result = list(result)
    return result


#read for specific student
@app.get("/students/{student_id}")
def get_student(student_id: int, db = Depends(create_session)):
    result = db.query(Student).filter(Student.id == student_id).first()
    if result is None:
        raise HTTPException(status_code=404, detail = "student not found")
    return result


@app.put("/students/{student_id}")
def student_update(student_id:int, student:StudentCreate,db = Depends(create_session)):
    result = db.query(Student).filter(Student.id == student_id).first()
    if result is None:
        raise HTTPException(status_code=404, detail="student not found")
    #new record updation    
    data = student.dict()
    for key, value in data.items():
        setattr(result, key, value)

    db.commit()
    db.refresh(result)
    return {"message":"student updated"}


@app.delete("/student/{student_id}")
def delete_student(student_id: int, db = Depends(create_session)):
    result = db.query(Student).filter(Student.id == student_id).first()
    if result is None:
        raise HTTPException(status_code=404, detail = "student not found")
    
    db.delete(result)
    db.commit()

    return {"message":"student deleted"}
