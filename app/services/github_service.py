import requests
from app.core.config import GITHUB_TOKEN, GITHUB_REPO


def create_issue(result, event):

    token = GITHUB_TOKEN
    repo = GITHUB_REPO

    print("Creating GitHub issue...")

    url = f"https://api.github.com/repos/{repo}/issues"

    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json"
    }

    title = f"[{result.get('severity')}] {result.get('error_type')} detected"

    body = f"""
🚨 Auto-detected Error

🔹 Service: {event.get("service")}
🔹 Endpoint: {event.get("endpoint")}
🔹 Method: {event.get("method")}

---

🧠 Error Details
Type: {result.get("error_type")}
Severity: {result.get("severity")}
Confidence: {result.get("confidence")}%

Message:
{event.get("message")}

---

💡 Suggested Fix
{result.get("suggested_fix")}
"""

    print("Token prefix:", token[:4])
    print("Repo:", repo)

    response = requests.post(
        url,
        json={"title": title, "body": body},
        headers=headers
    )

    print("GitHub Status Code:", response.status_code)
    print("GitHub Response:", response.text)