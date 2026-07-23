from fastapi import APIRouter
from Model.JobModel import JdRequest, JdResponse
from Prompts import GenerateJdPrompt
from Services.JdServices import GenerateJDService


router = APIRouter()

@router.post("/generate")
def generate_jd(job:JdRequest) -> JdResponse:

    message = GenerateJdPrompt(job)

    generateJdService = GenerateJDService(message)
    data = generateJdService.execute()

    return JdResponse(
        title = data.title,
        jd = data.jd,
    )
