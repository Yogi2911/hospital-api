from pydantic import BaseModel


class Patient(BaseModel):
    name: str
    age: int
    disease: str


class Doctor(BaseModel):
    name: str
    specialization: str