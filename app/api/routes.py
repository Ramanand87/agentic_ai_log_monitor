from fastapi import APIRouter
from app.models.schemas import LogEvent
from app.agents.analyzer import analyze_error
from app.agents.planner import handle_decision
from app.utils.hash_utils import generate_error_hash
from app.services.memory_service import error_exists, store_error

router = APIRouter()


@router.post("/log")
async def receive_log(event: LogEvent):

    print("\n🔥 LOG RECEIVED:")
    print(event)

    message = event.message
    error_hash = generate_error_hash(message)

    # 🔥 DUPLICATE CHECK (ONLY HERE)
    if error_exists(error_hash):
        print("🚫 Duplicate error → skipping AI")
        return {"status": "skipped"}

    # ✅ AI
    result = analyze_error(message)
    print("📊 Analyzer Result:", result)

    # ❗ DO NOT store here
    handle_decision(result, event.dict())

    return {"status": "processed"}