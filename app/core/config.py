import os
from dotenv import load_dotenv

load_dotenv()  # This loads .env from project root

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
GITHUB_REPO = os.getenv("GITHUB_REPO")
