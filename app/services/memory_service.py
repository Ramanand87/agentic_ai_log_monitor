from app.db.database import SessionLocal
from app.models.error_model import ErrorLog


def error_exists(error_hash: str):
    db = SessionLocal()

    exists = db.query(ErrorLog.id).filter(
        ErrorLog.error_hash == error_hash
    ).first()

    db.close()

    return exists is not None

def store_error(error_hash: str, result: dict):
    db = SessionLocal()

    existing = db.query(ErrorLog).filter(
        ErrorLog.error_hash == error_hash
    ).first()

    if existing:
        existing.occurrence_count += 1

    else:
        new_error = ErrorLog(
            error_hash=error_hash,
            error_type=result.get("error_type", "Unknown"),
            severity=result.get("severity", "Low"),
            suggested_fix=result.get("suggested_fix", "N/A"),
            confidence=result.get("confidence", 0),
            occurrence_count=1  # 🔥 IMPORTANT
        )
        db.add(new_error)

    db.commit()
    db.close()
    
def get_error_count(error_hash: str):
    db = SessionLocal()

    error = db.query(ErrorLog).filter(
        ErrorLog.error_hash == error_hash
    ).first()

    db.close()

    if error:
        return error.occurrence_count
    return 0

def is_first_occurrence(error_hash: str):
    return get_error_count(error_hash) == 0