import re
import fitz
import pdfplumber
import docx
import spacy

nlp = spacy.load("en_core_web_sm")
_ocr_engine = None


def get_ocr_engine():
    global _ocr_engine
    if _ocr_engine is None:
        from rapidocr_onnxruntime import RapidOCR
        _ocr_engine = RapidOCR()
    return _ocr_engine


COMMON_SKILLS = [
    "python", "java", "c", "c++", "javascript", "typescript", "html", "css",
    "sql", "mysql", "postgresql", "mongodb", "sqlite", "dbms", "flask",
    "fastapi", "django", "react", "node.js", "pandas", "numpy", "matplotlib",
    "plotly", "scikit-learn", "tensorflow", "keras", "pytorch", "opencv",
    "nlp", "spacy", "nltk", "artificial intelligence", "machine learning",
    "deep learning", "data structures", "algorithms", "graphic design",
    "git", "github", "docker", "aws", "linux", "excel", "power bi", "tableau"
]

SECTION_HEADERS = {
    "objective": ["career objective", "objective", "summary", "about me"],
    "education": ["education", "academic", "qualification"],
    "skills": ["technical skills", "skills", "core competencies"],
    "experience": ["experience", "work experience", "internship", "employment"],
    "projects": ["projects", "personal projects", "academic projects"],
    "certifications": ["certifications", "certificates", "courses"],
}


def extract_text_with_ocr(pdf_path):
    engine = get_ocr_engine()
    ocr_text = []
    doc = fitz.open(pdf_path)
    for page in doc[:2]:
        pix = page.get_pixmap(dpi=120)
        result, _ = engine(pix.tobytes("png"))
        if result:
            for item in result:
                ocr_text.append(item[1])
    return "\n".join(ocr_text)


def extract_text(file_path):
    text = ""
    if file_path.lower().endswith(".pdf"):
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
        if len(text.strip()) < 30:
            text = extract_text_with_ocr(file_path)
    elif file_path.lower().endswith(".docx"):
        doc = docx.Document(file_path)
        for para in doc.paragraphs:
            text += para.text + "\n"

    text = re.sub(r"\(cid:\d+\)", "", text)
    return text.strip()


def split_sections(text):
    sections = {key: [] for key in SECTION_HEADERS}
    current = None
    for raw_line in text.split("\n"):
        line = raw_line.strip()
        if not line:
            continue
        clean_header = re.sub(r"[^a-zA-Z\s]", "", line).strip().lower()
        matched_section = None
        for sec, aliases in SECTION_HEADERS.items():
            if clean_header in aliases:
                matched_section = sec
                break
        if matched_section:
            current = matched_section
            continue
        if current:
            sections[current].append(line)
    return sections


def extract_email(text):
    match = re.search(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text)
    return match.group(0) if match else "Not found"


def extract_phone(text):
    match = re.search(r"(\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}", text)
    return match.group(0).strip() if match else "Not found"


def extract_name(text):
    lines = [line.strip() for line in text.split("\n") if line.strip()]
    top_text = "\n".join(lines[:4])
    doc = nlp(top_text)
    for ent in doc.ents:
        if ent.label_ == "PERSON" and len(ent.text.split()) <= 4:
            return ent.text.strip()
    return lines[0] if lines else "Unknown"


def extract_skills(text):
    lower_text = text.lower()
    found = []
    for skill in COMMON_SKILLS:
        pattern = r"\b" + re.escape(skill) + r"\b"
        if re.search(pattern, lower_text):
            found.append(skill.upper() if len(skill) <= 4 else skill.title())
    return ", ".join(sorted(set(found))) if found else "None detected"


def extract_education(sections):
    edu_lines = sections.get("education", [])
    if edu_lines:
        return " | ".join(edu_lines[:3])
    return "Not specified"


def extract_experience_or_projects(sections):
    exp_lines = sections.get("experience", [])
    if exp_lines:
        return " | ".join(exp_lines[:3])
    proj_lines = sections.get("projects", [])
    if proj_lines:
        return "Project: " + " | ".join(proj_lines[:2])
    return "Fresher / Not listed"


def parse_resume(file_path):
    raw_text = extract_text(file_path)
    sections = split_sections(raw_text)
    return {
        "name": extract_name(raw_text),
        "email": extract_email(raw_text),
        "phone": extract_phone(raw_text),
        "skills": extract_skills(raw_text),
        "education": extract_education(sections),
        "experience": extract_experience_or_projects(sections),
    }