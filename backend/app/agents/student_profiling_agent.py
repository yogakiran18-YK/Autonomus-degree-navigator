import numpy as np
from sklearn.cluster import KMeans
from typing import List, Dict, Any

class StudentProfilingAgent:
    def __init__(self, n_clusters=3):
        self.n_clusters = n_clusters
        self.model = KMeans(n_clusters=self.n_clusters, random_state=42, n_init='auto')
        self.is_trained = False
        
    def profile_students(self, student_data: List[List[float]]) -> Dict[str, Any]:
        """
        Profiles students based on their performance/skills data using K-Means clustering.
        student_data should be a list of numerical features (e.g., [GPA, ML_score, NLP_score]).
        """
        if not student_data or len(student_data) < self.n_clusters:
            # Fallback mock profiling
            return {
                "clusters": {
                    0: "High Performers",
                    1: "Needs Improvement",
                    2: "Average Performers"
                },
                "student_assignments": [0, 1, 2, 0]
            }
            
        try:
            X = np.array(student_data)
            self.model.fit(X)
            self.is_trained = True
            
            labels = self.model.labels_.tolist()
            
            # Very basic cluster interpretation
            cluster_centers = self.model.cluster_centers_
            profile_labels = {}
            for i, center in enumerate(cluster_centers):
                # Assuming higher mean value across features means better performance
                score = np.mean(center)
                if score > 80:
                    profile_labels[i] = "Advanced"
                elif score > 60:
                    profile_labels[i] = "Intermediate"
                else:
                    profile_labels[i] = "Beginner"
                    
            return {
                "clusters": profile_labels,
                "student_assignments": labels
            }
            
        except Exception as e:
            return {"error": str(e)}
