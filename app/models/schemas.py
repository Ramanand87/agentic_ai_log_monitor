from pydantic import BaseModel
from typing import Optional

class LogEvent(BaseModel):
    message: str
    type: Optional[str] = None
    service: Optional[str] = None
    path: Optional[str] = None
    method: Optional[str] = None
