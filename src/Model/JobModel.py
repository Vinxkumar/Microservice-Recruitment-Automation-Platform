from pydantic import BaseModel

from Types.empType import EmpType


class JdRequest(BaseModel):
    title: str
    companyName: str
    pQualification: str
    mQualification: str
    techStack: list[str]
    expRange: EmpType

class JdResponse(BaseModel):
    id: int
    title: str
    jd: str

class JdClaudeResponse(BaseModel):
    title: str
    jd: str