# Automated Resume Parser

A web app built with Python and Flask that extracts candidate details from PDF and DOCX resumes and saves them in a searchable SQLite database.

Built during my Python Developer Internship at Codec Technologies.

## What it does

- Uploads single or multiple `.pdf` and `.docx` resumes at once
- Extracts text from normal PDFs using `pdfplumber` and falls back to `RapidOCR` for scanned/image PDFs
- Pulls out candidate name, email, phone number, technical skills, education, and project/work experience using `spaCy` and regex
- Stores parsed records in SQLite (`candidates.db`) so you can search by skill, name, or degree
- Exports all saved records to a `.csv` file

## Built with

- Python, Flask
- spaCy, pdfplumber, PyMuPDF, RapidOCR, python-docx
- SQLAlchemy, SQLite
- HTML, CSS

## Project files

```text
Automated-Resume-Parser/
├── app.py              # Flask routes, upload handling, search, and CSV export
├── parser_utils.py     # Text extraction, OCR fallback, and entity parsing
├── schema.sql          # Database table structure
├── requirements.txt    # Required Python packages
├── LICENSE             # MIT License
└── templates/
    └── index.html      # Web interface
```

## How to run it locally

1. Clone the repo and open the folder:
   ```bash
   git clone [https://github.com/suhanapadhi8081/Automated-Resume-Parser.git](https://github.com/suhanapadhi8081/Automated-Resume-Parser.git)
   cd Automated-Resume-Parser
   ```

2. Create a virtual environment and install packages:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   python -m spacy download en_core_web_sm
   ```

3. Start the server:
   ```bash
   python app.py
   ```
   Open `http://127.0.0.1:5000` in your browser.

## Author

**Suhana Padhi**  
B.Tech in Computer Science and Engineering (Artificial Intelligence), 2024–2028  
Rungta College of Engineering and Technology (CSVTU), Bhilai  
Python Developer Intern — Codec Technologies  
GitHub: [@suhanapadhi8081](https://github.com/suhanapadhi8081)

## License

This project is released under the MIT License. See [LICENSE](LICENSE).
