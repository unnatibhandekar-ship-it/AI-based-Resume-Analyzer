import os

from flask import Flask, render_template, request
from werkzeug.utils import secure_filename

from PyPDF2 import PdfReader
from docx import Document

from analyzer import analyze_resume


app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
ALLOWED_EXTENSIONS = {"pdf", "docx"}

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024


os.makedirs(UPLOAD_FOLDER, exist_ok=True)


def allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower()
        in ALLOWED_EXTENSIONS
    )


def extract_pdf_text(filepath):

    text = ""

    reader = PdfReader(filepath)

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text


def extract_docx_text(filepath):

    document = Document(filepath)

    text = []

    for paragraph in document.paragraphs:
        text.append(paragraph.text)

    return "\n".join(text)


def extract_text(filepath):

    extension = filepath.rsplit(".", 1)[1].lower()

    if extension == "pdf":
        return extract_pdf_text(filepath)

    if extension == "docx":
        return extract_docx_text(filepath)

    return ""


@app.route("/", methods=["GET", "POST"])
def index():

    if request.method == "POST":

        if "resume" not in request.files:
            return render_template(
                "index.html",
                error="Please upload a resume."
            )

        resume = request.files["resume"]

        job_description = request.form.get(
            "job_description",
            ""
        ).strip()

        if resume.filename == "":
            return render_template(
                "index.html",
                error="Please select a resume file."
            )

        if not job_description:
            return render_template(
                "index.html",
                error="Please enter a job description."
            )

        if not allowed_file(resume.filename):
            return render_template(
                "index.html",
                error="Only PDF and DOCX files are supported."
            )

        filename = secure_filename(resume.filename)

        filepath = os.path.join(
            app.config["UPLOAD_FOLDER"],
            filename
        )

        resume.save(filepath)

        try:
            resume_text = extract_text(filepath)

            if not resume_text.strip():
                return render_template(
                    "index.html",
                    error=(
                        "Could not extract text from the resume. "
                        "Please use a text-based PDF or DOCX file."
                    )
                )

            analysis = analyze_resume(
                resume_text,
                job_description
            )

            return render_template(
                "result.html",
                analysis=analysis
            )

        except Exception as error:

            return render_template(
                "index.html",
                error=f"Error processing resume: {error}"
            )

        finally:

            if os.path.exists(filepath):
                os.remove(filepath)

    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)