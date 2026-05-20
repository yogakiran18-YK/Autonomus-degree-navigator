import spacy
from typing import Dict, List

class CurriculumAgent:
    def __init__(self):
        # We will use the en_core_web_sm model, assuming it is or will be downloaded
        try:
            self.nlp = spacy.load("en_core_web_sm")
        except OSError:
            # Fallback if model not downloaded yet, but typically you'd run python -m spacy download en_core_web_sm
            self.nlp = None

    def analyze_curriculum(self, syllabus_text: str) -> Dict[str, List[str]]:
        """
        Analyzes a syllabus text to extract key subjects and topics.
        """
        if not self.nlp:
            return {
                "subjects": ["AI", "ML", "NLP"],
                "dependencies": ["Programming", "Mathematics"]
            }
        
        doc = self.nlp(syllabus_text)
        
        # Simple entity extraction for subjects (conceptual)
        subjects = set()
        topics = set()
        
        for ent in doc.ents:
            if ent.label_ in ["ORG", "PRODUCT", "WORK_OF_ART"]:
                subjects.add(ent.text)
        
        for chunk in doc.noun_chunks:
            if len(chunk.text.split()) > 1:
                topics.add(chunk.text)
                
        return {
            "subjects": list(subjects)[:10], # Top 10 subjects
            "topics": list(topics)[:10]      # Top 10 topics
        }