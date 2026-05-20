from sklearn.ensemble import RandomForestRegressor
import numpy as np
from typing import Dict, Any

class CareerSimulator:
    def __init__(self):
        self.model = RandomForestRegressor(n_estimators=10, random_state=42)
        # Mock training data (features: [GPA, Internships, Projects_Score, NLP_Score])
        X_mock = np.array([[3.5, 1, 80, 75], [3.8, 2, 90, 85], [3.0, 0, 60, 50]])
        # Labels: Employability score out of 100
        y_mock = np.array([75, 92, 55])
        self.model.fit(X_mock, y_mock)
        
    def simulate(self, profile: Dict[str, Any]) -> Dict[str, Any]:
        """
        Simulates career outcomes based on student profile.
        Expects profile to have a 'features' key with a list of 4 numerical values.
        """
        features = profile.get("features", [])
        if not features or len(features) != 4:
            return {
                "predicted_role": "AI Engineer",
                "employability_score": 91,
                "note": "Default fallback (missing or invalid features)"
            }
            
        try:
            score = self.model.predict([features])[0]
            
            # Simple heuristic for role prediction based on score
            if score > 85:
                role = "Senior Data Scientist"
            elif score > 70:
                role = "AI Engineer"
            else:
                role = "Data Analyst"
                
            return {
                "predicted_role": role,
                "employability_score": round(score, 2)
            }
        except Exception as e:
            return {
                "error": str(e)
            }