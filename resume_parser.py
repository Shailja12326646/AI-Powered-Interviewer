import PyPDF2
import re

def parse_resume(pdf_file):
    reader = PyPDF2.PdfReader(pdf_file)
    text = ""
    for page in reader.pages:
        text += page.extract_text()

    skills = []
    skill_keywords = [
        "C++", "Python", "Java", "SQL", "Machine Learning",
        "Data Analysis", "Pandas", "Numpy", "DSA"
    ]

    for skill in skill_keywords:
        if re.search(skill, text, re.IGNORECASE):
            skills.append(skill)

    return {
        "text": text,
        "skills": skills
    }
