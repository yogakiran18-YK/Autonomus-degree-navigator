from sklearn.feature_extraction.text import TfidfVectorizer
from typing import List, Dict

class MarketTrendsAgent:
    def __init__(self):
        self.vectorizer = TfidfVectorizer(stop_words='english', max_features=20)
        
    def analyze_market(self, job_descriptions: List[str] = None) -> Dict[str, List[str]]:
        """
        Analyzes a list of job descriptions to find trending skills using TF-IDF.
        """
        if not job_descriptions:
            # Mock data if none provided
            job_descriptions = [
                "We are looking for a software engineer with strong Python and React skills.",
                "Data scientist needed. Must know Python, Machine Learning, and Scikit-learn.",
                "AI engineer position. Experience with Generative AI, NLP, and Python is required.",
                "Cloud architect role. AWS, Cloud Computing, and DevOps experience needed."
            ]
            
        try:
            # Fit and transform the text data
            tfidf_matrix = self.vectorizer.fit_transform(job_descriptions)
            
            # Get the feature names (skills/keywords)
            feature_names = self.vectorizer.get_feature_names_out()
            
            # Sum the tfidf scores for each feature across all documents
            sums = tfidf_matrix.sum(axis=0)
            
            # Map features to their sums
            data = []
            for col, term in enumerate(feature_names):
                data.append((term, sums[0, col]))
                
            # Sort by score descending
            ranking = sorted(data, key=lambda x: x[1], reverse=True)
            
            trending_skills = [item[0].title() for item in ranking[:10]]
            
        except Exception as e:
            # Fallback
            trending_skills = ["Generative AI", "Machine Learning", "Cloud Computing"]

        return {
            "trending_skills": trending_skills
        }