from sqlalchemy import Column, Integer, String, Text
from app.db.database import Base


class ErrorLog(Base):
    __tablename__ = "error_logs"

    id = Column(Integer, primary_key=True, index=True)
    error_hash = Column(String(256), unique=True, index=True)
    error_type = Column(String(100))
    severity = Column(String(20))
    suggested_fix = Column(Text)
    confidence = Column(Integer)
    occurrence_count = Column(Integer, default=1)