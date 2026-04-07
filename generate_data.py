import random
import pickle
from faker import Faker
from database import SessionLocal, nosql_db
from user.models import User
from course.models import Course, Enrollment
from graph_engine import kg

fake = Faker()

def generate_data():
    db = SessionLocal()
    print("Starting data generation...")

    # 1. Generate Users (Relational DB)
    users = []
    for _ in range(200): # 200-500 as per requirements
        user = User(name=fake.name(), email=fake.unique.email())
        db.add(user)
        users.append(user)
    db.commit()

    # 2. Generate Courses (Relational DB + Knowledge Graph)
    skills_pool = [
        "Python", "SQL", "FastAPI", "Docker", "Machine Learning", "Data Science", 
        "Linux", "React", "AWS", "Kubernetes", "PostgreSQL", "MongoDB", "Redis", 
        "Celery", "Django", "TypeScript", "Node.js", "Git", "CI/CD", "PyTorch", 
        "TensorFlow", "NLP", "Computer Vision", "GraphQL", "Microservices", 
        "Kafka", "RabbitMQ", "C++", "Rust", "Go", "System Design"
    ]
    courses = []
    
    for i in range(1, 51): # 50 courses
        course_title = f"Advanced {random.choice(skills_pool)} - {i}"
        course = Course(title=course_title, price=random.randint(50, 200))
        db.add(course)
        db.flush() # Flush to get the course.id before commit
        courses.append(course)
        
        # Add course and skills to Knowledge Graph
        kg.add_course_node(
            course_id=course.id,
            requires_skills=random.sample(skills_pool, k=random.randint(2, 5)),
            teaches_skills=random.sample(skills_pool, k=random.randint(3, 7))
        )
    db.commit()

    # 3. Generate Learning Materials (NoSQL)
    for course in courses:
        modules = [
            {"module_id": 1, "title": "Introduction", "content_type": "video", "url": fake.url()},
            {"module_id": 2, "title": "Practice", "content_type": "quiz", "questions_count": random.randint(5, 15)}
        ]
        # Store in TinyDB
        nosql_db.insert({"course_id": course.id, "modules": modules})

    # 4. Generate Enrollments (Relational DB)
    for user in users:
        # Each user buys 1 to 5 courses
        bought_courses = random.sample(courses, k=random.randint(1, 5))
        for bc in bought_courses:
            enrollment = Enrollment(user_id=user.id, course_id=bc.id)
            db.add(enrollment)
    db.commit()

    db.close()

    with open("knowledge_graph.pkl", "wb") as f:
        pickle.dump(kg.G, f)
        print("Knowledge Graph saved to knowledge_graph.pkl")

    print("Data generated successfully!")
    print(f"Knowledge Graph stats: {kg.get_graph_info()}")

if __name__ == "__main__":
    # Clear the old NoSQL database before generating new data
    nosql_db.truncate()
    generate_data()

