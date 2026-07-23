from dotenv import load_dotenv
load_dotenv()

import uvicorn
from fastapi import FastAPI, Request
from Routes.JobDescriptionRoutes import router as generate_jd

app = FastAPI(title="Microservice")

@app.middleware("http")
async def log_raw_body(request: Request, call_next):
    if request.url.path == "/api/generate":
        body = await request.body()
        print(f"[RAW] Headers: {dict(request.headers)}")
        print(f"[RAW] Body bytes: {body!r}")
        print(f"[RAW] Body length: {len(body)}")
    response = await call_next(request)
    return response

@app.get("/")
def read_root():
    return "Hello Im a microservice for Recruitment Automation Platform"

app.include_router(generate_jd, prefix="/api", tags=["Jd"])