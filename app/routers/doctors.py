from fastapi import APIRouter, HTTPException

from app.models.schemas import Doctor
from app.data.database import doctors


router = APIRouter(
    prefix="/doctors",
    tags=["Doctors"]
)


@router.get("/")
def get_doctors():

    return {
        "count": len(doctors),
        "doctors": doctors
    }


@router.get("/{doctor_id}")
def get_doctor(doctor_id: int):

    for doctor in doctors:

        if doctor["id"] == doctor_id:
            return doctor

    raise HTTPException(
        status_code=404,
        detail="Doctor not found"
    )


@router.post("/")
def create_doctor(doctor: Doctor):

    new_doctor = {
        "id": len(doctors) + 1,
        **doctor.model_dump()
    }

    doctors.append(new_doctor)

    return {
        "message": "Doctor created successfully",
        "doctor": new_doctor
    }