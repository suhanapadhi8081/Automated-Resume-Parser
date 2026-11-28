# Automated Resume Parser

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![Flask](https://img.shields.io/badge/Flask-Web%20Framework-black)
![spaCy](https://img.shields.io/badge/NLP-spaCy-09A3D5)
![SQLAlchemy](https://img.shields.io/badge/Database-SQLite%20%2F%20SQLAlchemy-lightgrey)
![License](https://img.shields.io/badge/License-MIT-green)

**Automated Resume Parser** is a full-stack Python and NLP web application designed to streamline candidate screening by extracting structured profiles—including contact information, technical skills, education, and experience—from PDF (both digital and scanned) and DOCX resumes into a searchable relational database.

> **Internship Deliverable:** Developed during the Python Developer Internship at **Codec Technologies** (Oct–Nov 2026).

---

## Key Features

* **Multi-Format Batch Ingestion:** Upload single or multiple `.pdf` and `.docx` resumes simultaneously via a clean, responsive dashboard.
* **Hybrid Text & OCR Pipeline:** Uses `PDFPlumber` for digital PDFs and `python-docx` for Word files, with an automatic lazy-loaded `PyMuPDF` + `RapidOCR` fallback for scanned or image-based PDFs.
* **NLP & Section-Aware Entity Extraction:** Combines `spaCy` (`en_core_web_sm`) Named Entity Recognition with compiled regex patterns and section segmentation (`Summary`, `Education`, `Technical Skills`, `Experience`, `Projects`) to prevent cross-section misclassification.
* **Artifact Sanitization:** Automatically strips LaTeX/PDF font glyph encoding artifacts such as `(cid:xxx)` tokens.
* **Real-Time Search & Filtering:** Query stored candidate records instantaneously by candidate name, technical skill, academic qualification, or role.
* **One-Click CSV Export:** Export filtered or complete candidate databases directly into a structured `.csv` report for HR workflows.

---

## Tech Stack

| Layer | Technologies |
| :--- | :--- |
| **Backend & Routing** | Python 3.9+, Flask, Werkzeug |
| **Document & OCR Processing** | PDFPlumber, PyMuPDF (`fitz`), RapidOCR (`onnxruntime`), python-docx |
| **NLP & Parsing** | spaCy (`en_core_web_sm`), Regular Expressions (`re`) |
| **Database & ORM** | SQLAlchemy, SQLite (`candidates.db`) / PostgreSQL compatible |
| **Frontend** | HTML5, CSS3, Jinja2 Templates |

---

## Project Structure

```text
Automated-Resume-Parser/
├── app.py                     # Flask routes, file upload pipeline, search, and CSV export
├── parser_utils.py            # Hybrid text extraction, OCR fallback, NLP, and section parsing
├── schema.sql                 # Relational database table schema
├── requirements.txt           # Project dependencies
├── README.md                  # Documentation and setup guide
├── LICENSE                    # MIT License
├── CONTRIBUTING.md            # Contribution guidelines
├── .gitignore                 # Excluded virtual environments, databases, and uploads
├── templates/
│   └── index.html             # Searchable candidate dashboard and batch upload UI
└── docs/
    ├── PROJECT_REPORT.md      # System design and methodology notes
    └── DATA_DICTIONARY.md     # Database schema and field definitions
```

---

## Local Setup & Installation

1. **Clone the repository**
   ```bash
   git clone [https://github.com/suhanapadhi8081/Automated-Resume-Parser.git](https://github.com/suhanapadhi8081/Automated-Resume-Parser.git)
   cd Automated-Resume-Parser
   ```

2. **Create and activate a virtual environment**
   * **Windows (PowerShell):**
     ```powershell
     py -m venv venv
     .\venv\Scripts\Activate.ps1
     ```
   * **macOS / Linux:**
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```

3. **Install dependencies and download the spaCy NLP model**
   ```bash
   pip install -r requirements.txt
   python -m spacy download en_core_web_sm
   ```

4. **Run the application**
   ```bash
   python app.py
   ```
   Open **`http://127.0.0.1:5000`** in your browser.

---

## Architecture & Workflow

1. **File Validation & Ingestion:** Validates file extensions (`.pdf`, `.docx`) and stores uploads safely before processing.
2. **Text Extraction & Normalization:** Extracts raw text via `PDFPlumber`/`python-docx`, triggers `RapidOCR` if selectable text is under threshold, and cleans encoding noise.
3. **Section Segmentation:** Maps document lines into logical resume blocks so academic degrees and project descriptions are isolated accurately.
4. **Entity Extraction & Storage:** Extracts Name, Email, Phone, Skills, Education, and Experience, then persists records into SQLite via `SQLAlchemy`.

---

## Future Enhancements

* Semantic resume-to-job-description similarity scoring using sentence embeddings.
* Support for bulk ZIP archive uploads and automated duplicate candidate detection.
* Role-based authentication and cloud PostgreSQL deployment.

---

## Author

**Suhana Padhi**  
B.Tech in Computer Science and Engineering (Artificial Intelligence), 2024–2028  
Rungta College of Engineering and Technology (CSVTU), Bhilai  
Python Developer Intern — Codec Technologies  
GitHub: [@suhanapadhi8081](https://github.com/suhanapadhi8081)
