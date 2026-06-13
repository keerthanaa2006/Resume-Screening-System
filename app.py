from flask import Flask, render_template, request
from utils.parser import extract_text
from utils.skills import extract_skills
from utils.matcher import calculate_match_score
from utils.skill_matcher import compare_skills
import os

app = Flask(__name__)

UPLOAD_FOLDER = "resumes"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload():

    try:
        if "resume" not in request.files:
            return "No file selected"

        file = request.files["resume"]

        filepath = os.path.join(
            app.config["UPLOAD_FOLDER"],
            file.filename
        )

        file.save(filepath)

        resume_text = extract_text(filepath)
        skills = extract_skills(resume_text)
        job_description = request.form["job_description"]

        score = calculate_match_score(
            resume_text,
            job_description
        )
        matched_skills, missing_skills = compare_skills(
             skills,
             job_description
       )

        return render_template(
        "result.html",
        score=score,
        matched_skills=matched_skills,
        missing_skills=missing_skills,
        skills=skills
    )

    except Exception as e:
        return f"ERROR: {str(e)}"
 

if __name__ == "__main__":
    app.run(debug=True)