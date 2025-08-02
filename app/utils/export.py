import csv
from io import StringIO
from markupsafe import Markup

def export_as_html(parsed_blocks, original_filename, full_log_lines=None):
    html_lines = []
    html_lines.append(f"<html><head><title>{original_filename} Export</title></head><body>")
    html_lines.append("<style>.highlight { background-color: #ffcccc; color: #900; font-weight: bold; font-family: monospace; }</style>")
    html_lines.append(f"<h2>Log Export: {original_filename}</h2>")

    if full_log_lines:
        suspicious_line_nums = {b['line_number'] for b in parsed_blocks}
        html_lines.append("<pre>")
        for i, line in enumerate(full_log_lines):
            line_num = i + 1
            if line_num in suspicious_line_nums:
                html_lines.append(f'<span class="highlight">{line_num}: >> {line.strip()}</span>')
            else:
                html_lines.append(f'{line_num}: {line.strip()}')
        html_lines.append("</pre>")
    else:
        for block in parsed_blocks:
            html_lines.append(f"<p><b>Suspicious Line {block['line_number']} — Keyword: {block['keyword']}</b></p>")
            html_lines.append("<pre>")
            for i, line in enumerate(block['lines']):
                line_num = block['line_number']
                if i == block['highlight_index']:
                    html_lines.append(f'<span class="highlight">{line_num}: >> {line.strip()}</span>')
            html_lines.append("</pre><hr>")

    html_lines.append("</body></html>")
    return "\n".join(html_lines)


def export_as_csv(parsed_blocks, full_log_lines=None):
    output = StringIO()
    writer = csv.writer(output)

    if full_log_lines:
        suspicious_line_nums = {b['line_number'] for b in parsed_blocks}
        writer.writerow(["Line Number", "Log Content", "Suspicious?"])
        for i, line in enumerate(full_log_lines):
            line_num = i + 1
            flag = "Yes" if line_num in suspicious_line_nums else ""
            content = f">> {line.strip()}" if flag else line.strip()
            writer.writerow([line_num, content, flag])
    else:
        writer.writerow(["Line Number", "Matched Keyword", "Content"])
        for block in parsed_blocks:
            for i, line in enumerate(block["lines"]):
                if i == block["highlight_index"]:
                    writer.writerow([block["line_number"], block["keyword"], line.strip()])

    return output.getvalue()
