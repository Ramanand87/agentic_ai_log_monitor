from app.db.database import engine, Base
from app.models.error_model import ErrorLog

Base.metadata.create_all(bind=engine)

print("Tables created successfully.")