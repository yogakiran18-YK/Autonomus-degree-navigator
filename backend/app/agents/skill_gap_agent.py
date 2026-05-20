class SkillGapAnalyzer:
    def analyze_gap(self, student_skills, market_skills):
        return list(set(market_skills) - set(student_skills))