from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv("API_KEY")
API_BASE_URL = os.getenv("API_BASE_URL")
LLM_NAME = os.getenv("LLM_NAME")
EMPLOYEE_DATA_FILE_ADDRESS = os.getenv("EMPLOYEE_DATA_FILE_ADDRESS")
