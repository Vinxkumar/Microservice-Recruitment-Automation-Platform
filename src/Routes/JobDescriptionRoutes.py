from fastapi import APIRouter
from Model.JobModel import JdRequest, JdResponse
from Prompts import GenerateJdPrompt
from Services.JdServices import GenerateJDService


router = APIRouter()

@router.post("/generate/{job_id}")
def generate_jd(job_id: int, job:JdRequest) -> JdResponse:

    message = GenerateJdPrompt(job)

    generateJdService = GenerateJDService(message)
    data = generateJdService.execute()

    return JdResponse(
        id = job_id,
        title = data.title,
        jd = data.jd,
    )
