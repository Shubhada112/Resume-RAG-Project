"""
generate_resumes.py

Generates a set of diverse, realistic resumes with GENUINE differentiated
technical content (real skills per role, real experience descriptions) and
saves them as .txt files in resumes/.

Run it with:
    python generate_resumes.py
"""

import os
import random

OUTPUT_DIR = "resumes"

FIRST_NAMES = [
    "Aarav", "Priya", "Rohan", "Ananya", "Vikram", "Neha", "Arjun", "Kavya",
    "Rahul", "Sneha", "Karan", "Ishita", "Aditya", "Meera", "Siddharth",
    "Pooja", "Nikhil", "Divya", "Varun", "Riya", "Sanjay", "Tanvi",
    "Manish", "Shreya", "Akash", "Nisha", "Ravi", "Anjali", "Deepak", "Simran",
    "Amit", "Kiran", "Suresh", "Lakshmi", "Vivek"
]
LAST_NAMES = [
    "Sharma", "Patel", "Kumar", "Singh", "Reddy", "Iyer", "Gupta", "Nair",
    "Verma", "Rao", "Joshi", "Mehta", "Desai", "Kapoor", "Malhotra",
    "Chopra", "Bhat", "Pillai", "Das", "Menon"
]

ROLES = {
    "Software Engineer": {
        "skills_pool": ["Python", "Java", "C++", "Data Structures", "Algorithms",
                         "REST APIs", "Git", "SQL", "Unit Testing", "Microservices",
                         "System Design", "Spring Boot", "Docker"],
        "experience": [
            "Designed and implemented REST APIs serving {n}K+ daily requests, reducing average latency by {pct}%.",
            "Refactored a monolithic service into microservices using Docker and Spring Boot, cutting deployment time by {pct}%.",
            "Wrote and maintained unit and integration tests, increasing code coverage from {low}% to {high}%.",
            "Led a team of {team} engineers in delivering a customer-facing feature under a {weeks}-week deadline.",
        ],
        "degree": "B.Tech in Computer Science",
    },
    "Frontend Developer": {
        "skills_pool": ["JavaScript", "TypeScript", "React", "Redux", "HTML", "CSS",
                         "Webpack", "Next.js", "Tailwind CSS", "Jest", "Figma", "Accessibility"],
        "experience": [
            "Built a React + TypeScript dashboard used by {n}K+ monthly active users.",
            "Migrated a legacy jQuery codebase to React, improving page load time by {pct}%.",
            "Implemented WCAG-compliant accessibility improvements across {n} core pages.",
            "Collaborated with designers in Figma to ship a redesigned onboarding flow, increasing conversion by {pct}%.",
        ],
        "degree": "B.E in Information Technology",
    },
    "Backend Developer": {
        "skills_pool": ["Node.js", "Express", "Python", "Django", "PostgreSQL", "MongoDB",
                         "Redis", "GraphQL", "RabbitMQ", "AWS", "Docker", "CI/CD"],
        "experience": [
            "Built a Node.js/Express backend handling {n}K+ transactions per day with 99.9% uptime.",
            "Designed a PostgreSQL schema and query layer that reduced average query time by {pct}%.",
            "Implemented a Redis caching layer, reducing database load by {pct}%.",
            "Set up CI/CD pipelines on AWS, cutting deployment time from hours to under {mins} minutes.",
        ],
        "degree": "B.Tech in Computer Science",
    },
    "Data Scientist": {
        "skills_pool": ["Python", "Pandas", "NumPy", "Scikit-learn", "Machine Learning",
                         "Statistics", "SQL", "Tableau", "A/B Testing", "Feature Engineering", "XGBoost"],
        "experience": [
            "Built a churn prediction model with {acc}% accuracy, deployed to production for {n}K+ customers.",
            "Ran A/B tests on pricing changes, informing a decision that increased revenue by {pct}%.",
            "Developed feature engineering pipelines processing {n}K+ rows of transactional data daily.",
            "Presented findings to leadership using Tableau dashboards, driving a {pct}% improvement in retention.",
        ],
        "degree": "M.Tech in Data Science",
    },
    "Machine Learning Engineer": {
        "skills_pool": ["Python", "PyTorch", "TensorFlow", "Machine Learning", "Deep Learning",
                         "NLP", "Computer Vision", "MLOps", "Docker", "AWS SageMaker", "Hugging Face"],
        "experience": [
            "Trained and deployed a deep learning model achieving {acc}% accuracy on a production NLP task.",
            "Built an MLOps pipeline using SageMaker, reducing model deployment time by {pct}%.",
            "Fine-tuned transformer models with Hugging Face for a document classification system used by {n}K+ users.",
            "Optimized inference latency of a computer vision model by {pct}% using quantization.",
        ],
        "degree": "M.Tech in Artificial Intelligence",
    },
    "DevOps Engineer": {
        "skills_pool": ["AWS", "Kubernetes", "Docker", "Terraform", "Jenkins", "CI/CD",
                         "Linux", "Ansible", "Prometheus", "Grafana", "Bash", "GitOps"],
        "experience": [
            "Managed Kubernetes clusters running {n}+ microservices with 99.9% uptime.",
            "Automated infrastructure provisioning using Terraform, cutting environment setup time by {pct}%.",
            "Built CI/CD pipelines in Jenkins, reducing release cycle time from days to {mins} minutes.",
            "Set up Prometheus/Grafana monitoring, cutting mean time to detect incidents by {pct}%.",
        ],
        "degree": "B.Tech in Computer Science",
    },
    "QA Engineer": {
        "skills_pool": ["Selenium", "Test Automation", "Python", "Java", "API Testing",
                         "Postman", "JIRA", "Regression Testing", "Cypress", "Load Testing"],
        "experience": [
            "Built an automated regression test suite in Selenium, reducing manual testing time by {pct}%.",
            "Wrote API test suites in Postman covering {n}+ endpoints across microservices.",
            "Led load testing efforts that identified and resolved a critical bottleneck under {n}K concurrent users.",
            "Reduced production bug escape rate by {pct}% through improved test coverage.",
        ],
        "degree": "B.E in Information Technology",
    },
    "Product Manager": {
        "skills_pool": ["Product Strategy", "Roadmapping", "SQL", "A/B Testing", "Agile",
                         "User Research", "JIRA", "Stakeholder Management", "Figma", "Data Analysis"],
        "experience": [
            "Owned the roadmap for a product used by {n}K+ users, prioritizing features that grew engagement by {pct}%.",
            "Ran user research and A/B tests that informed a redesign, increasing conversion by {pct}%.",
            "Coordinated across engineering, design, and sales to ship {n} major releases per quarter.",
            "Defined success metrics and used SQL to track KPIs across a {team}-person cross-functional team.",
        ],
        "degree": "MBA in Product Management",
    },
    "UI/UX Designer": {
        "skills_pool": ["Figma", "User Research", "Wireframing", "Prototyping", "Adobe XD",
                         "Usability Testing", "Design Systems", "Accessibility", "Sketch"],
        "experience": [
            "Designed and tested prototypes in Figma, improving task completion rate by {pct}%.",
            "Built and maintained a design system used across {n}+ product screens.",
            "Conducted usability testing sessions with {n}+ users, informing key redesign decisions.",
            "Led accessibility audits, bringing {n}+ pages to WCAG AA compliance.",
        ],
        "degree": "B.Des in Interaction Design",
    },
    "Data Analyst": {
        "skills_pool": ["SQL", "Excel", "Python", "Tableau", "Power BI", "Data Visualization",
                         "Statistics", "ETL", "A/B Testing"],
        "experience": [
            "Built SQL-based reporting pipelines used by {team}+ stakeholders across the company.",
            "Created Tableau dashboards tracking KPIs for a {n}K-user product.",
            "Automated ETL processes, reducing manual reporting time by {pct}%.",
            "Analyzed A/B test results that informed a {pct}% improvement in checkout conversion.",
        ],
        "degree": "B.Sc in Statistics",
    },
}


def make_resume(first, last, role_name, role_info):
    name = f"{first} {last}"
    email = f"{first.lower()}.{last.lower()}@email.com"
    phone = f"9{random.randint(100000000, 999999999)}"

    years_exp = random.choice([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    num_skills = random.randint(6, 9)
    skills = random.sample(role_info["skills_pool"], min(num_skills, len(role_info["skills_pool"])))

    exp_lines = random.sample(role_info["experience"], k=min(3, len(role_info["experience"])))
    exp_lines = [
        line.format(
            n=random.randint(5, 500),
            pct=random.randint(10, 60),
            low=random.randint(20, 40),
            high=random.randint(70, 95),
            team=random.randint(3, 12),
            weeks=random.randint(2, 8),
            mins=random.randint(5, 30),
            acc=random.randint(80, 97),
        )
        for line in exp_lines
    ]

    grad_year = random.randint(2013, 2023)
    university = random.choice([
        "IIT Bombay", "IIT Delhi", "NIT Trichy", "Pune University", "VJTI Mumbai",
        "Anna University", "BITS Pilani", "Delhi University", "Mumbai University"
    ])

    company_a = random.choice(["TechNova", "CloudWorks", "DataForge", "NexGen Systems",
                                "BrightPath Labs", "Quantum Solutions", "Vertex Technologies"])
    company_b = random.choice(["StartUp Hub", "InnovateX", "PixelCraft", "ByteWorks",
                                "Skyline Digital", "CoreLogic Inc", "Apex Analytics"])

    resume = f"""{name}
{role_name} | {email} | {phone}

Summary
{role_name} with {years_exp}+ years of experience in {role_name.lower()} focused roles.

Skills
{", ".join(skills)}

Experience
{role_name} at {company_a} ({2024 - min(years_exp, 3)}-Present)
{exp_lines[0]}

{role_name} at {company_b} ({2024 - years_exp}-{2024 - min(years_exp, 3)})
{exp_lines[1] if len(exp_lines) > 1 else exp_lines[0]}

Education
{role_info['degree']}, {university}, {grad_year}
"""
    return resume


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    used_names = set()
    role_names = list(ROLES.keys())
    count = 0
    target = 35

    while count < target:
        first = random.choice(FIRST_NAMES)
        last = random.choice(LAST_NAMES)
        if (first, last) in used_names:
            continue
        used_names.add((first, last))

        role_name = role_names[count % len(role_names)]
        role_info = ROLES[role_name]

        resume_text = make_resume(first, last, role_name, role_info)
        filename = f"{first}_{last}.txt".replace(" ", "_")
        filepath = os.path.join(OUTPUT_DIR, filename)

        with open(filepath, "w", encoding="utf-8") as f:
            f.write(resume_text)

        count += 1

    print(f"Generated {count} resumes in '{OUTPUT_DIR}/' across {len(ROLES)} roles:")
    for r in ROLES:
        print(f"  - {r}")


if __name__ == "__main__":
    main()