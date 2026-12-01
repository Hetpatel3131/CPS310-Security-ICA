"""Application configuration loaded from environment variables."""

import os

from dotenv import load_dotenv

load_dotenv()

EVENT_API_KEY = os.getenv("EVENT_API_KEY")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD")
