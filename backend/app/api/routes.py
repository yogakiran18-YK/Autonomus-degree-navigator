from fastapi import APIRouter
from app.models.schemas import (
    CurriculumRequest, MarketTrendsRequest, StudentProfileRequest, 
    CareerSimulatorRequest, RoadmapRequest, SkillGapRequest
)
from app.agents.curriculum_agent import CurriculumAgent
from app.agents.market_trends_agent import MarketTrendsAgent
from app.agents.student_profiling_agent import StudentProfilingAgent
from app.agents.career_simulator_agent import CareerSimulator
from app.agents.roadmap_agent import RoadmapAgent
from app.agents.skill_gap_agent import SkillGapAnalyzer

router = APIRouter()

# Initialize agents
curriculum_agent = CurriculumAgent()
market_trends_agent = MarketTrendsAgent()
student_profiling_agent = StudentProfilingAgent()
career_simulator_agent = CareerSimulator()
roadmap_agent = RoadmapAgent()
skill_gap_agent = SkillGapAnalyzer()

@router.get("/health")
def health_check():
    return {"status": "healthy"}

@router.post("/curriculum")
def analyze_curriculum(request: CurriculumRequest):
    return curriculum_agent.analyze_curriculum(request.syllabus_text)

@router.post("/market-trends")
def analyze_market_trends(request: MarketTrendsRequest):
    return market_trends_agent.analyze_market(request.job_descriptions)

@router.post("/student-profile")
def profile_students(request: StudentProfileRequest):
    return student_profiling_agent.profile_students(request.student_data)

@router.post("/simulate-career")
def simulate_career(request: CareerSimulatorRequest):
    return career_simulator_agent.simulate({"features": request.features})

@router.post("/generate-roadmap")
def generate_roadmap(request: RoadmapRequest):
    return roadmap_agent.generate_roadmap(request.current_skills, request.target_skill)

@router.post("/skill-gap")
def analyze_skill_gap(request: SkillGapRequest):
    gap = skill_gap_agent.analyze_gap(request.student_skills, request.market_skills)
    return {"missing_skills": gap}