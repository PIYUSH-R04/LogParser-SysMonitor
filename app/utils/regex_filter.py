import re

def filter_by_regex(lines, regex_pattern):
    """
    Filters lines by a regex pattern.
    Supports flags if regex ends with /i or similar (like /pattern/i).
    """
    pattern = regex_pattern.strip()
    flags = 0

    if pattern.startswith("/") and pattern.count("/") >= 2:
        parts = pattern.rsplit("/", 2)
        try:
            body, _, flag_str = parts
            body = body.strip("/")
            if 'i' in flag_str:
                flags |= re.IGNORECASE
            pattern = body
        except Exception:
            pass

    try:
        regex = re.compile(pattern, flags)
        return [line for line in lines if regex.search(line)]
    except re.error:
        return lines
