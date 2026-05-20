from pydantic import BaseModel
from typing import List, Optional

class CurriculumRequest(BaseModel):
    syllabus_text: str

class MarketTrendsRequest(BaseModel):
    job_descriptions: Optional[List[str]] = None

class StudentProfileRequest(BaseModel):
    student_data: List[List[float]]

class CareerSimulatorRequest(BaseModel):
    features: List[float]

class RoadmapRequest(BaseModel):
    current_skills: List[str]
    target_skill: str

class SkillGapRequest(BaseModel):
    student_skills: List[str]
    market_skills: List[str]
