from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()

MONGO_URI=os.getenv("MONGO_URI")

client=MongoClient(MONGO_URI)

db=client["cricket_scraper"]

matches_collection=db["matches"]
squads_collection=db["squads"]
live_collection=db["live_scores"]
scorecard_collection=db["scorecards"]