# SystemMonitor

**SystemMonitor** is a locally executable log parsing and inspection utility designed for identifying suspicious activity patterns within system-generated log files. The application allows users to define matching strategies, thresholds, and keyword sets and structured log visualization with highlighting for potential threats.

---

## Table of Contents

* [Features](#features)
* [Installation and Setup](#installation-and-setup)
* [Project Structure](#project-structure)
* [Usage Guide](#usage-guide)
* [Technical Implementation Details](#technical-implementation-details)
* [Future Improvements](#future-improvements)

---

## Features

* **Multi-file Upload Support**
  Allows uploading multiple `.log`, `.txt`, or `.conf` files.

* **Suspicious Pattern Detection**
  Matches lines based on predefined and custom keyword sets using configurable matching strategies (direct, fuzzy, partial).

* **Threshold Control**
  Supports configurable thresholds for fuzzy and partial matching (default: 70%).

* **Custom Keyword Ingestion**
  Allows importing custom keyword sets via text file upload. These are merged with the system default keyword list for analysis.

* **Line Number Preservation**
  Suspicious lines are highlighted while preserving original line numbers from the uploaded file.

* **Color-Coded Visualization**
  Highlighting in red is used for suspicious lines. The system differentiates between view modes for better analysis.

* **Export Capability**
  Parsed logs can be exported as:

  * HTML (with styling preserved)
  * CSV (structured, tabular)

* **Modular Matching Algorithm Support**
  Includes:

  * **Direct**: Strict keyword presence.
  * **Fuzzy**: Uses Levenshtein distance via RapidFuzz.
  * **Partial**: Allows partial matching of keywords in line content.

* **Stateless, No Database Dependency**
  Operates entirely on a file-based approach. No authentication, sessions, or persistent data storage has been implemented.

---

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/PIYUSH-R04/LogParser-SysMonitor.git
cd SystemMonitor
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python run.py
```

Then visit `http://127.0.0.1:5000` in your browser.

---

## Project Structure

```plaintext
LoggerGT/
├── app/
│   ├── __init__.py
│   ├── routes/
│   │   ├── dashboard.py
│   │   ├── upload.py
│   │   ├── viewer.py
│   ├── utils/
│   │   ├── parser.py
│   │   ├── export.py
|   |   |── matcher.py
│   │   ├── default_keywords.py
│   ├── templates/
│   │   ├── base.html
│   │   ├── dashboard.html
│   │   ├── upload.html
│   │   ├── viewer.html
│   ├── static/
│   │   └── css/
│   │       └── style.css
│   └── storage/
│       ├── uploaded/
│       ├── keywords/
│       └── parsed/
├── run.py
├── requirements.txt
└── README.md
```

---

## Usage Guide

### Uploading Logs

1. Navigate to the dashboard.
2. Click "Upload Logs" → `/upload`
3. Upload one or more log files.
4. Optionally upload a `.txt` file containing custom keywords (one per line).
6. Submit to parse logs.

After submission, the user is redirected to the `/view` page to inspect results.

### Viewing Logs

1. Select a file from the dropdown.
2. Choose between:

   * Full Log View
   * Suspicious Logs Only
3. Update matching method and threshold.
4. Re-parse and inspect highlighted suspicious entries.
5. Optionally export results in CSV or HTML format.

---

## Technical Implementation Details

### Log Parsing

Implemented in `utils/parser.py`, the parsing process reads line-by-line and applies the selected matching strategy. Matching is case-insensitive.

* **Direct Match**: Performs `keyword in line`
* **Fuzzy Match**: Uses `rapidfuzz.fuzz.partial_ratio()`
* **Partial Match**: Applies substring matching on normalized text

Matching logic returns the line number and the matched keyword.

### Highlighting Strategy

In the viewer, lines matched as suspicious are prepended with `>> ` and rendered with `.highlight` CSS styling. In full mode, these lines are shown inline; in suspicious-only mode, only matched lines are shown with dividers.

### Keyword System

* **Default Keywords**: Stored in `default_keywords.py` as a list of strings.
* **Custom Keywords**: Uploaded and saved in `/storage/keywords` as `.txt` files, then merged during parsing.

### Export

Located in `utils/export.py`, exporting to HTML or CSV builds:

* Styled HTML documents with highlights
* Clean CSV with line number, message content, and matched keyword

### Error Handling

* Unsupported file types are rejected.
* Non-parsable or empty files are handled.
* Threshold inputs are validated to lie within \[0, 100].

---

## Future Improvements

* Add authentication and access control
* Support for regex-based matching
* Log stream ingestion via webhook
* Enable live monitoring with auto-refresh view
* Categorized highlighting categories (warning, error, info)
* Interactive search and filter in the viewer

---

## License

This project is provided under the MIT License. See [LICENSE](./LICENSE) for details.
