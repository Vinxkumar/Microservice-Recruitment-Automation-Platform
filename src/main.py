import uvicorn
from fastapi import FastAPI
from Routes.JobDescriptionRoutes import router as generate_jd
from dotenv import load_dotenv
app = FastAPI(title="Microservice")

load_dotenv()
@app.get("/")
def read_root():
    return "Hello Im a microservice for Recruitment Automation Platform"

app.include_router(generate_jd, prefix="/jd", tags=["Jd"])

