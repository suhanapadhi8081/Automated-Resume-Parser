# Automated Resume Parser

A Python and Flask web application that extracts structured candidate profiles—including contact information, technical skills, education, and project/work experience—from PDF (text-based and scanned) and DOCX resumes into a searchable SQLite/PostgreSQL database.

> **Internship Project:** Built as part of the Python Developer Internship at Codec Technologies. Supports multi-file batch parsing, keyword filtering, and CSV report generation.

## Project features

* Multi-format document ingestion supporting `.pdf` and `.docx` resumes
* Hybrid text extraction using `PDFPlumber` for digital PDFs and `RapidOCR` + `PyMuPDF` fallback for scanned/image-based PDFs
* Named Entity Recognition (NER) via `spaCy` (`en_core_web_sm`) combined with regex and section-aware parsing
* Automated extraction of candidate name, email, phone number, technical skills, education, and experience/projects
* Relational persistence using `SQLAlchemy` (SQLite default, PostgreSQL compatible)
* Real-time multi-field search across skills, education, candidate names, and roles
* One-click CSV export of parsed candidate records

## Folder structure

```text
Automated-Resume-Parser/
├── app.py                     # Flask application routes, upload handling, and CSV export
├── parser_utils.py            # Text extraction, OCR fallback, NLP, and section-aware parsing
├── schema.sql                 # Relational database schema definition
├── requirements.txt           # Python dependencies
├── README.md                  # Project overview and setup guide
├── LICENSE                    # MIT License
├── CONTRIBUTING.md            # Contribution guidelines
├── .gitignore                 # Files and directories ignored by Git
├── templates/
│   └── index.html             # Searchable dashboard and batch upload UI
└── docs/
    ├── PROJECT_REPORT.md      # Architecture, methodology, and evaluation notes
    └── DATA_DICTIONARY.md     # Database table and extracted field specifications