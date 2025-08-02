import os
from .default_keywords import default_keywords
from .matcher import match_direct, match_fuzzy, match_partial

def load_custom_keywords(keyword_dir):
    keywords = []
    for fname in os.listdir(keyword_dir):
        fpath = os.path.join(keyword_dir, fname)
        with open(fpath, 'r', encoding='utf-8') as f:
            keywords += [line.strip() for line in f if line.strip()]
    return keywords

def get_match_function(method):
    return {
        "direct": match_direct,
        "fuzzy": match_fuzzy,
        "partial": match_partial
    }.get(method, match_direct)

def parse_log_file(filepath, keywords, method="direct", threshold=70):
    with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
        lines = f.readlines()

    match_func = get_match_function(method)
    suspicious_blocks = []

    for i, line in enumerate(lines):
        for keyword in keywords:
            matched = (
                match_func(line, keyword)
                if method != "fuzzy" else match_fuzzy(line, keyword, threshold)
            )
            if matched:
                start = max(0, i - 5)
                end = min(len(lines), i + 6)
                block = {
                    "line_number": i + 1,
                    "matched_line": i,
                    "lines": lines[start:end],
                    "highlight_index": i - start,
                    "keyword": keyword
                }
                suspicious_blocks.append(block)
                break
    return suspicious_blocks


def detect_matches_only(lines, keywords, method="direct", threshold=70):
    match_func = get_match_function(method)
    suspicious_blocks = []

    for i, line in enumerate(lines):
        for keyword in keywords:
            matched = (
                match_func(line, keyword)
                if method != "fuzzy" else match_fuzzy(line, keyword, threshold)
            )
            if matched:
                suspicious_blocks.append({
                    "line_number": i + 1,
                    "content": line.strip(),
                    "keyword": keyword
                })
                break
    return suspicious_blocks
