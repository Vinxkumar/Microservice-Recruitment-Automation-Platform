from pydantic import BaseModel

from Types.experienceRange import ExperienceRange


class JdRequest(BaseModel):
    title: str
    companyName: str
    pQualification: str
    mQualification: str
    techStack: list[str]
    # expRange: ExperienceRange

class JdResponse(BaseModel):
    # id: int | None
    title: str
    jd: str

class JdClaudeResponse(BaseModel):
    title: str
    jd: str