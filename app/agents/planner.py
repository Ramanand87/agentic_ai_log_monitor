from app.utils.hash_utils import generate_error_hash
from app.services.memory_service import store_error, get_error_count
from app.services.github_service import create_issue


def handle_decision(result: dict, original_event):

    print("Planner evaluating decision...")

    message = original_event.get("message", "")
    error_hash = generate_error_hash(message)

    count = get_error_count(error_hash)

    # 🔥 escalation (optional)
    if count >= 2:
        print("Escalating severity due to repetition")
        result["severity"] = "High"

    # ✅ ALWAYS create issue (first time guaranteed)
    print("🚀 Creating GitHub issue...")
    create_issue(result, original_event)

    # ✅ STORE AFTER ISSUE
    store_error(error_hash, result)