from sqlalchemy.orm import Session

from app.models import Clinic, Doctor, License
from app.schemas import ClinicCreate, DoctorUpdate


def create_clinic(
    db: Session,
    clinic_data: ClinicCreate
):
    try:
        clinic = Clinic(
            **clinic_data.model_dump()
        )

        db.add(clinic)
        db.commit()
        db.refresh(clinic)

        return clinic

    except Exception:
        db.rollback()
        raise


def get_clinic_detail(
    db: Session,
    clinic_id: int
):
    return (
        db.query(Clinic)
        .filter(Clinic.id == clinic_id)
        .first()
    )


def update_doctor(
    db: Session,
    doctor_id: int,
    doctor_data: DoctorUpdate
):
    doctor = (
        db.query(Doctor)
        .filter(Doctor.id == doctor_id)
        .first()
    )

    if not doctor:
        return None

    update_data = doctor_data.model_dump(
        exclude_unset=True
    )

    try:
        for key, value in update_data.items():
            setattr(doctor, key, value)

        db.commit()
        db.refresh(doctor)

        return doctor

    except Exception:
        db.rollback()
        raise


def delete_license(
    db: Session,
    license_id: int
):
    license = (
        db.query(License)
        .filter(License.id == license_id)
        .first()
    )

    if not license:
        return None

    try:
        db.delete(license)
        db.commit()

        return license

    except Exception:
        db.rollback()
        raise
