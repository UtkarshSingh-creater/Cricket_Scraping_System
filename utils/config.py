import os
from dotenv import load_dotenv

load_dotenv()

BASE_URL="https://crex.com/schedule"

MONGO_URI=os.getenv("MONGO_URI")

PAGE_LOAD_WAIT=3

MATCH_INFO_TAB="match info"
SCORECARD_TAB="scorecard"