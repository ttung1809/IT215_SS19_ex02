from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import Base, engine, get_db
from app.schemas import (
    ClinicCreate,
    ClinicDetailResponse,
    DoctorUpdate,
    DoctorResponse
)
from app.service import (
    create_clinic,
    get_clinic_detail,
    update_doctor,
    delete_license
)

import app.models


Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="Medical Management API"
)


@app.post(
    "/clinics",
    response_model=ClinicDetailResponse,
    status_code=status.HTTP_201_CREATED
)
def create_clinic_api(
    clinic_data: ClinicCreate,
    db: Session = Depends(get_db)
):
    return create_clinic(db, clinic_data)


@app.get(
    "/clinics/{clinic_id}",
    response_model=ClinicDetailResponse,
    status_code=status.HTTP_200_OK
)
def get_clinic_api(
    clinic_id: int,
    db: Session = Depends(get_db)
):
    clinic = get_clinic_detail(db, clinic_id)

    if not clinic:
        raise HTTPException(
            status_code=404,
            detail="Clinic not found"
        )

    return clinic


@app.patch(
    "/doctors/{doctor_id}",
    response_model=DoctorResponse,
    status_code=status.HTTP_200_OK
)
def update_doctor_api(
    doctor_id: int,
    doctor_data: DoctorUpdate,
    db: Session = Depends(get_db)
):
    doctor = update_doctor(
        db,
        doctor_id,
        doctor_data
    )

    if not doctor:
        raise HTTPException(
            status_code=404,
            detail="Doctor not found"
        )

    return doctor


@app.delete(
    "/licenses/{license_id}",
    status_code=status.HTTP_200_OK
)
def delete_license_api(
    license_id: int,
    db: Session = Depends(get_db)
):
    license = delete_license(db, license_id)

    if not license:
        raise HTTPException(
            status_code=404,
            detail="License not found"
        )

    return {
        "message": "License deleted successfully",
        "license_id": license_id
    }
