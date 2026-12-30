
# Knowledge-Based Course Recommendation System

# 1. Knowledge Base
courses = {
    "Machine Learning": {
        "interest": ["AI", "Data Science"],
        "skills": ["Python", "Mathematics"],
        "career": ["AI Engineer", "Data Scientist"]
    },

    "Web Development": {
        "interest": ["Web Development", "Programming"],
        "skills": ["HTML", "CSS", "JavaScript"],
        "career": ["Web Developer", "Software Engineer"]
    },

    "Cyber Security": {
        "interest": ["Cyber Security", "Networking"],
        "skills": ["Networking", "Linux"],
        "career": ["Security Analyst", "Ethical Hacker"]
    },

    "Data Science": {
        "interest": ["AI", "Data Science"],
        "skills": ["Python", "Statistics", "SQL"],
        "career": ["Data Scientist", "Data Analyst"]
    },

    "Cloud Computing": {
        "interest": ["Cloud", "Networking"],
        "skills": ["Linux", "Networking", "Python"],
        "career": ["Cloud Engineer", "DevOps Engineer"]
    }
}

# 2. Get Student Details
print("=== COURSE RECOMMENDATION SYSTEM ===")

interest = input("Enter your interest: ").strip().title()
career = input("Enter your career goal: ").strip().title()

skills = input(
    "Enter your skills separated by commas: "
).split(",")

skills = [skill.strip().title() for skill in skills]

# 3. Recommendation Engine
recommendations = {}

for course, details in courses.items():

    score = 0

    # Check interest
    if interest in details["interest"]:
        score += 2

    # Check career goal
    if career in details["career"]:
        score += 3

    # Check matching skills
    matching_skills = set(skills) & set(details["skills"])
    score += len(matching_skills)

    if score > 0:
        recommendations[course] = score

# 4. Display Recommendations
print("\n=== RECOMMENDED COURSES ===")

if recommendations:

    sorted_courses = sorted(
        recommendations.items(),
        key=lambda item: item[1],
        reverse=True
    )

    for course, score in sorted_courses:
        print(course, "- Match Score:", score)

else:
    print("No suitable courses found.")
