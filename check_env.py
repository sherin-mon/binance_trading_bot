from dotenv import load_dotenv
import os

load_dotenv()

print("KEY:", os.getenv("API_KEY"))
print("SECRET:", os.getenv("API_SECRET"))
