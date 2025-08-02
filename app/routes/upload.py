import os
from flask import Blueprint, request, redirect, url_for, render_template, current_app, flash
from werkzeug.utils import secure_filename
from ..utils.default_keywords import default_keywords
from ..utils.parser import load_custom_keywords, parse_log_file

bp = Blueprint('upload', __name__)

ALLOWED_EXTENSIONS = {'txt', 'log', 'conf'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


@bp.route("/upload", methods=["GET", "POST"])
def upload():
    if request.method == "POST":
        log_files = request.files.getlist("logfiles")
        keyword_file = request.files.get("keywordfile")
        method = request.form.get("method", "direct")
        threshold = int(request.form.get("threshold", 70))

        uploaded_paths = []
        for file in log_files:
            if file and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                save_path = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
                file.save(save_path)
                uploaded_paths.append((filename, save_path))

        if keyword_file and allowed_file(keyword_file.filename):
            keyword_path = os.path.join(current_app.config['KEYWORDS_FOLDER'], secure_filename(keyword_file.filename))
            keyword_file.save(keyword_path)

        custom_keywords = load_custom_keywords(current_app.config['KEYWORDS_FOLDER'])
        all_keywords = list(set(default_keywords + custom_keywords))

        for filename, path in uploaded_paths:
            result = parse_log_file(path, all_keywords, method=method, threshold=threshold)
            parsed_path = os.path.join(current_app.config['PARSED_FOLDER'], filename + ".parsed.txt")
            with open(parsed_path, "w", encoding="utf-8") as f:
                for block in result:
                    f.write(f"Suspicious line {block['line_number']} (keyword: {block['keyword']}):\n")
                    for i, line in enumerate(block['lines']):
                        prefix = ">> " if i == block["highlight_index"] else "   "
                        f.write(f"{prefix}{line}")
                    f.write("\n" + "-" * 40 + "\n\n")

        if uploaded_paths:
            last_uploaded_filename = uploaded_paths[-1][0]
            return redirect(url_for("viewer.view_logs", logfile=last_uploaded_filename, view_mode="full", method=method, threshold=threshold))
        else:
            flash("No valid log files uploaded.")
            return redirect(url_for("upload.upload"))

    return render_template("upload.html")
