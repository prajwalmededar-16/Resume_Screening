# utils.py
import re
from collections import Counter

# A starter skills list. Extend as needed.
COMMON_SKILLS = [
    "python","java","c++","c","javascript","react","nodejs","node","django","flask",
    "sql","mysql","postgresql","mongodb","aws","azure","gcp","docker","kubernetes",
    "html","css","tensorflow","keras","pytorch","machine learning","data science",
    "nlp","git","linux","bash","spark","hadoop","rest","api","redis","celery",
    "typescript","bootstrap","material-ui","spring","hibernate"
]

# normalize skill tokens for simple matching
def extract_skills(text, top_k=20):
    if not text:
        return []
    t = text.lower()
    found = []
    for skill in COMMON_SKILLS:
        # flexible match
        pattern = r'\b' + re.escape(skill) + r'\b'
        if re.search(pattern, t):
            found.append(skill)
    # also capture capitalized names like "SQL" or "C++" already covered by lower
    # return unique list
    # score by frequency
    counts = Counter()
    for skill in found:
        counts[skill] += 1
    return list(dict.fromkeys(found))[:top_k]

def extract_experience(text):
    """
    Heuristic: look for 'X years', 'X+ years', range years and return best guess
    """
    if not text:
        return "Unknown"
    t = text.lower()
    # find patterns like '5 years', '5+ years', 'three years' (numbers)
    patterns = [
        r'(\d{1,2})\s*\+\s*years',
        r'(\d{1,2})\s*-\s*(\d{1,2})\s*years',
        r'(\d{1,2})\s*years',
        r'(\d)\s*yrs'
    ]
    years = []
    for pat in patterns:
        matches = re.findall(pat, t)
        for m in matches:
            if isinstance(m, tuple):
                # range capture
                try:
                    nums = [int(x) for x in m if x.isdigit()]
                    if nums:
                        years.append(max(nums))
                except:
                    pass
            else:
                try:
                    years.append(int(m))
                except:
                    pass
    if years:
        # return maximum found as candidate experience
        return f"{max(years)} years"
    # try to detect durations like 2018-2021 and compute difference
    yr_matches = re.findall(r'(\b20\d{2})\s*[-–]\s*(\b20\d{2})', t)
    diffs = []
    for a,b in yr_matches:
        try:
            diffs.append(abs(int(b)-int(a)))
        except:
            pass
    if diffs:
        return f"{max(diffs)} years"
    return "Unknown"
