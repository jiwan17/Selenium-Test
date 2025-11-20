from dotenv import load_dotenv
import os

load_dotenv()  # loads .env from the current directory
BASE_URL = os.getenv("BASE_URL")
USERNAME = os.getenv("USERNAME")
PASSWORD = os.getenv("PASSWORD")
print("--------------", USERNAME)