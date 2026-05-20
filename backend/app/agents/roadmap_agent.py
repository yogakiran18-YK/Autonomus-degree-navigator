from typing import List, Dict, Any

class RoadmapAgent:
    def __init__(self):
        # Mock dependency graph (could be connected to Neo4j in reality)
        self.knowledge_graph = {
            "Python": ["Machine Learning", "Data Analysis"],
            "Mathematics": ["Machine Learning", "Deep Learning"],
            "Machine Learning": ["Deep Learning", "NLP"],
            "Deep Learning": ["Generative AI", "Computer Vision"],
            "NLP": ["Generative AI"]
        }
        
    def generate_roadmap(self, current_skills: List[str], target_skill: str) -> Dict[str, Any]:
        """
        Generates an adaptive academic roadmap to reach a target skill.
        Uses a basic BFS pathfinding on the mock knowledge graph.
        """
        if target_skill in current_skills:
            return {"roadmap": [], "message": "Target skill already acquired."}
            
        # Very simple BFS to find path from any current skill to target skill
        # If no current skills, start from a common root (e.g., Python/Math)
        start_nodes = current_skills if current_skills else ["Python", "Mathematics"]
        
        queue = [(node, [node]) for node in start_nodes]
        visited = set(start_nodes)
        
        while queue:
            current_node, path = queue.pop(0)
            
            if current_node == target_skill:
                # Return the steps to take (excluding already known skills)
                roadmap_steps = [step for step in path if step not in current_skills]
                return {
                    "roadmap": roadmap_steps,
                    "target": target_skill,
                    "estimated_time_months": len(roadmap_steps) * 2
                }
                
            for neighbor in self.knowledge_graph.get(current_node, []):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append((neighbor, path + [neighbor]))
                    
        return {
            "roadmap": ["Fundamentals", target_skill],
            "message": "No direct path found in graph. Suggesting standard path."
        }
