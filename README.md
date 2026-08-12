# Medical Management API

## Database

Create the MySQL database:

```sql
CREATE DATABASE IF NOT EXISTS medical_management_db
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;
```

Then check the MySQL username/password in `app/database.py`.

Default connection:

`mysql+pymysql://root:123456@localhost/medical_management_db`

## Install

```bash
pip install -r requirements.txt
```

## Run

```bash
uvicorn app.main:app --reload
```

Swagger:

http://127.0.0.1:8000/docs

## Endpoints

- POST /clinics
- GET /clinics/{clinic_id}
- PATCH /doctors/{doctor_id}
- DELETE /licenses/{license_id}

## Relationships

Clinic 1-N Doctor 1-1 License

Doctor.license uses `uselist=False`.

License.doctor_id uses `unique=True`.

All write operations use try/except with `db.rollback()`.
