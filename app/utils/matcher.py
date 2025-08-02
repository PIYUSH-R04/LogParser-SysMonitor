from rapidfuzz import fuzz

def match_direct(line, keyword):
    return keyword.lower() in line.lower()

def match_fuzzy(line, keyword, threshold):
    ratio = fuzz.partial_ratio(keyword.lower(), line.lower())
    return ratio >= threshold

def match_partial(line, keyword):
    return keyword.lower() in line.lower() or keyword.lower() in line.lower().replace(" ", "")
