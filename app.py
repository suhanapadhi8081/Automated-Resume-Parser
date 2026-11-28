import csv
import io
import os
from flask import Flask, render_template, request, redirect, url_for, flash, Response
from flask_sqlalchemy import SQLAlchemy
from werkzeug.utils import secure_filename
from parser_utils import parse_resume

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "resume_parser_secret")

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv(
    "DATABASE_URL", "sqlite:///" + os.path.join(BASE_DIR, "candidates.db")
)
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


class Candidate(db.Model):
    __tablename__ = "candidates"
    id = db.Column(db.Integer, primary_key=True)
    filename = db.Column(db.String(200), nullable=False)
    name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120))
    phone = db.Column(db.String(50))
    skills = db.Column(db.Text)
    education = db.Column(db.Text)
    experience = db.Column(db.Text)


with app.app_context():
    db.create_all()


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        files = request.files.getlist("resume")
        if not files or all(f.filename == "" for f in files):
            flash("Please choose at least one PDF or DOCX resume.")
            return redirect(url_for("index"))

        count = 0
        for file in files:
            if file and file.filename.lower().endswith((".pdf", ".docx")):
                filename = secure_filename(file.filename)
                filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)
                file.save(filepath)

                parsed = parse_resume(filepath)
                candidate = Candidate(
                    filename=filename,
                    name=parsed["name"],
                    email=parsed["email"],
                    phone=parsed["phone"],
                    skills=parsed["skills"],
                    education=parsed["education"],
                    experience=parsed["experience"],
                )
                db.session.add(candidate)
                count += 1

        db.session.commit()
        flash(f"Successfully parsed {count} resume(s).")
        return redirect(url_for("index"))

    query = request.args.get("q", "").strip()
    if query:
        search = f"%{query}%"
        candidates = Candidate.query.filter(
            (Candidate.name.ilike(search))
            | (Candidate.skills.ilike(search))
            | (Candidate.education.ilike(search))
            | (Candidate.experience.ilike(search))
        ).order_by(Candidate.id.desc()).all()
    else:
        candidates = Candidate.query.order_by(Candidate.id.desc()).all()

    return render_template("index.html", candidates=candidates, query=query)


@app.route("/export")
def export_csv():
    candidates = Candidate.query.order_by(Candidate.id.desc()).all()
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["ID", "Name", "Email", "Phone", "Skills", "Education", "Experience", "File"])
    for c in candidates:
        writer.writerow([c.id, c.name, c.email, c.phone, c.skills, c.education, c.experience, c.filename])

    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={"Content-Disposition": "attachment; filename=parsed_candidates.csv"}
    )


@app.route("/delete/<int:candidate_id>", methods=["POST"])
def delete_candidate(candidate_id):
    candidate = Candidate.query.get_or_404(candidate_id)
    db.session.delete(candidate)
    db.session.commit()
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)