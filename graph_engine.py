import networkx as nx

class KnowledgeGraph:
    def __init__(self):
        self.G = nx.DiGraph()

    def add_course_node(self, course_id: int, requires_skills: list, teaches_skills: list):
        course_node = f"Course_{course_id}"
        self.G.add_node(course_node, type="course")
        
        for skill in requires_skills:
            self.G.add_node(skill, type="skill")
            self.G.add_edge(course_node, skill, relation="REQUIRES")
            
        for skill in teaches_skills:
            self.G.add_node(skill, type="skill")
            self.G.add_edge(course_node, skill, relation="TEACHES")
            
    def get_graph_info(self):
        return {
            "nodes_count": self.G.number_of_nodes(),
            "edges_count": self.G.number_of_edges()
        }

kg = KnowledgeGraph()

