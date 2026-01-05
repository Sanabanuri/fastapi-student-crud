from pydantic import BaseModel

class StudentCreate(BaseModel):
    name: str
    age: int
    gender: str
    contact: str