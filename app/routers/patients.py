from fastapi import APIRouter, HTTPException

from app.models.schemas import Patient
from app.data.database import patients


router = APIRouter(
    prefix="/patients",
    tags=["Patients"]
)


@router.get("/")
def get_patients():
    return {
        "count": len(patients),
        "patients": patients
    }


@router.get("/{patient_id}")
def get_patient(patient_id: int):

    for patient in patients:

        if patient["id"] == patient_id:
            return patient

    raise HTTPException(
        status_code=404,
        detail="Patient not found"
    )


@router.post("/")
def create_patient(patient: Patient):

    new_patient = {
        "id": len(patients) + 1,
        **patient.model_dump()
    }

    patients.append(new_patient)

    return {
        "message": "Patient created successfully",
        "patient": new_patient
    }


@router.delete("/{patient_id}")
def delete_patient(patient_id: int):

    for patient in patients:

        if patient["id"] == patient_id:

            patients.remove(patient)

            return {
                "message": "Patient deleted successfully"
            }

    raise HTTPException(
        status_code=404,
        detail="Patient not found"
    )