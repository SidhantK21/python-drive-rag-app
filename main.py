import os
import uvicorn
from dotenv import load_dotenv

load_dotenv()

os.makedirs("logs", exist_ok=True)
os.makedirs("downloads", exist_ok=True)

if not os.path.exists("logs/app.log"):
    open("logs/app.log", "w").close()
    print("logs/app.log created")

if not os.path.exists("logs/error.log"):
    open("logs/error.log", "w").close()
    print("logs/error.log created")


uvicorn.run("src.server:app", host="0.0.0.0", port=3000)