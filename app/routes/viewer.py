import os
from flask import Blueprint, redirect, render_template, request, current_app, send_file, url_for
from ..utils.default_keywords import default_keywords
from ..utils.parser import load_custom_keywords, parse_log_file, detect_matches_only
from ..utils.export import export_as_html, export_as_csv
import io
import csv

bp = Blueprint("viewer", __name__)

@bp.route("/view", methods=["GET", "POST"])
def view_logs():
    upload_dir = current_app.config["UPLOAD_FOLDER"]
    keyword_dir = current_app.config["KEYWORDS_FOLDER"]
    files = [f for f in os.listdir(upload_dir) if f.endswith(('.log', '.txt', '.conf'))]

    if request.method == "POST":
        selected_file = request.form.get("logfile")
        view_mode = request.form.get("view_mode", "suspicious")
        method = request.form.get("method", "direct")
        threshold = int(request.form.get("threshold", 70))
    else:
        selected_file = request.args.get("logfile")
        view_mode = request.args.get("view_mode", "suspicious")
        method = request.args.get("method", "direct")
        threshold = int(request.args.get("threshold", 70))

    content = []
    if selected_file:
        file_path = os.path.join(upload_dir, selected_file)
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                lines = f.readlines()

            custom_keywords = load_custom_keywords(keyword_dir)
            all_keywords = list(set(default_keywords + custom_keywords))

            if view_mode == "suspicious":
                matches = detect_matches_only(lines, all_keywords, method=method, threshold=threshold)
                for match in matches:
                    content.append(f">> {match['content']}")
                    content.append("----------------------------------------")
            else:
                match_lines = set(
                    m["line_number"]
                    for m in detect_matches_only(lines, all_keywords, method=method, threshold=threshold)
                )
                for i, line in enumerate(lines):
                    prefix = ">> " if (i + 1) in match_lines else ""
                    content.append(f"{prefix}{line.strip()}")

        except FileNotFoundError:
            content.append("File not found or deleted.")

    return render_template("viewer.html", files=files, content=content,
                           selected_file=selected_file, view_mode=view_mode,
                           method=method, threshold=threshold)



from flask import Response
from ..utils.export import export_as_html, export_as_csv

@bp.route("/export", methods=["POST"])
def export_log():
    selected_file = request.form.get("logfile")
    method = request.form.get("method", "direct")
    threshold = int(request.form.get("threshold", 70))
    format = request.form.get("format", "html")
    view_mode = request.form.get("view_mode", "suspicious")

    log_path = os.path.join(current_app.config["UPLOAD_FOLDER"], selected_file)
    with open(log_path, encoding="utf-8") as f:
        original_lines = f.readlines()

    custom_keywords = load_custom_keywords(current_app.config["KEYWORDS_FOLDER"])
    all_keywords = list(set(default_keywords + custom_keywords))
    parsed_blocks = parse_log_file(log_path, all_keywords, method=method, threshold=threshold)

    if format == "html":
        html = export_as_html(parsed_blocks, selected_file, full_log_lines=original_lines if view_mode == "full" else None)
        return Response(html, mimetype="text/html",
                        headers={"Content-Disposition": f"attachment; filename={selected_file}.export.html"})

    elif format == "csv":
        csv_data = export_as_csv(parsed_blocks, full_log_lines=original_lines if view_mode == "full" else None)
        return Response(
            csv_data,
            mimetype="text/csv",
            headers={"Content-Disposition": f"attachment; filename={selected_file}.export.csv"}
        )

    return redirect(url_for("viewer.view_logs"))
