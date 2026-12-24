
import re
from pathlib import Path

from pypdf import PdfReader
from docx import Document


def extract_resume_text(uploaded_file):
    """Extract text from PDF, DOCX or TXT resume."""

    extension = Path(uploaded_file.name).suffix.lower()

    uploaded_file.seek(0)

    if extension == ".pdf":
        reader = PdfReader(uploaded_file)
        text = "\n".join(
            page.extract_text() or ""
            for page in reader.pages
        )

    elif extension == ".docx":
        document = Document(uploaded_file)
        text = "\n".join(
            paragraph.text
            for paragraph in document.paragraphs
        )

    elif extension == ".txt":
        text = uploaded_file.read().decode(
            "utf-8", errors="ignore"
        )

    else:
        raise ValueError("Upload a PDF, DOCX or TXT resume.")

    uploaded_file.seek(0)
    return text


def extract_section(text, headings):
    """Extract text between a section heading and the next heading."""

    lines = text.splitlines()
    collecting = False
    result = []

    all_headings = [
        "education", "academic details", "qualification",
        "experience", "work experience", "internship",
        "professional experience", "skills", "technical skills",
        "projects", "certifications", "certificates",
        "contact", "personal details", "summary", "objective"
    ]

    for line in lines:
        clean_line = line.strip()
        lower_line = clean_line.lower().strip(" :")

        if not clean_line:
            continue

        if any(lower_line == h for h in headings):
            collecting = True
            continue

        if collecting and any(lower_line == h for h in all_headings):
            break

        if collecting:
            result.append(clean_line)

    return "\n".join(result)


def parse_resume(text):
    """Extract common profile details from resume text."""

    data = {}

    # Email
    email = re.search(
        r'[\w.+-]+@[\w-]+\.[\w.-]+',
        text
    )

    if email:
        data["email"] = email.group(0)

    # Phone number
    phone = re.search(
        r'(?:\+91[\s-]?)?[6-9]\d{9}',
        text
    )

    if phone:
        data["phone"] = phone.group(0)

    # LinkedIn
    linkedin = re.search(
        r'https?://(?:www\.)?linkedin\.com/[^\s|]+',
        text,
        re.IGNORECASE
    )

    if linkedin:
        data["linkedin_url"] = linkedin.group(0).rstrip(".,)")

    # GitHub
    github = re.search(
        r'https?://(?:www\.)?github\.com/[^\s|]+',
        text,
        re.IGNORECASE
    )

    if github:
        data["github_url"] = github.group(0).rstrip(".,)")

    # Skills: only identify skills from this known list.
    known_skills = [
        "Python", "Django", "Flask", "MySQL", "SQL",
        "HTML", "CSS", "JavaScript", "React",
        "Node.js", "MongoDB", "Machine Learning",
        "Artificial Intelligence", "TensorFlow",
        "Pandas", "NumPy", "Git", "GitHub",
        "REST API", "Bootstrap", "C"
    ]

    lower_text = text.lower()

    found_skills = [
        skill for skill in known_skills
        if skill.lower() in lower_text
    ]

    if found_skills:
        data["skills"] = "\n".join(found_skills)

    # Education section
    education = extract_section(
        text,
        ["education", "academic details", "qualification"]
    )

    if education:
        data["education"] = education

    # Experience section
    experience = extract_section(
        text,
        [
            "experience",
            "work experience",
            "internship",
            "professional experience"
        ]
    )

    if experience:
        data["experience"] = experience

    # Summary / objective
    about = extract_section(
        text,
        ["summary", "professional summary", "objective", "career objective"]
    )

    if about:
        data["about"] = about

    return data
