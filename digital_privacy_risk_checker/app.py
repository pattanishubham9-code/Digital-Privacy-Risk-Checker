from flask import Flask, render_template, request
import re

app = Flask(__name__)

PATTERNS = [
    ("Email address", re.compile(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", re.I),
     "Email addresses can identify or contact a person.", "Medium"),
    ("Phone number", re.compile(r"(?<!\w)(?:\+?\d{1,3}[\s.-]?)?(?:\d[\s.-]?){9,12}(?!\w)"),
     "Phone numbers can be used to contact or identify someone.", "Medium"),
    ("Payment-card-like number", re.compile(r"(?<!\d)(?:\d[ -]?){13,19}(?!\d)"),
     "A number resembles a payment card number. Verify it carefully; this pattern can produce false positives.", "High"),
    ("Possible API key / secret", re.compile(r"\b(?:api[_-]?key|secret|token|password)\s*[:=]\s*['\"]?[\w\-./+=]{6,}", re.I),
     "A credential-like value may be exposed. Never share real passwords or keys.", "High"),
    ("Home address keyword", re.compile(r"\b(?:home address|residential address|my address|flat no\.?|house no\.?)\b", re.I),
     "The text may contain residential address information.", "Medium"),
    ("Government ID keyword", re.compile(r"\b(?:aadhaar|passport number|pan number|social security number|national id)\b", re.I),
     "The text refers to a government identity identifier. Avoid sharing the actual number.", "High"),
]

def redact_match(match):
    value = match.group(0)
    if len(value) <= 4:
        return "*" * len(value)
    return value[:2] + "*" * max(3, len(value) - 4) + value[-2:]

def analyze_text(text):
    findings = []
    score = 0
    for label, pattern, explanation, severity in PATTERNS:
        matches = list(pattern.finditer(text))
        if matches:
            # Show counts, not the matched values, so the report does not repeat sensitive data.
            count = len(matches)
            points = {"Low": 5, "Medium": 15, "High": 25}[severity]
            score += points * min(count, 3)
            findings.append({
                "label": label,
                "count": count,
                "severity": severity,
                "explanation": explanation
            })
    score = min(score, 100)
    if score >= 60:
        level = "High"
        summary = "Several high-impact privacy indicators were detected. Review and remove sensitive details before sharing."
    elif score >= 25:
        level = "Moderate"
        summary = "Some personal or sensitive information indicators were detected. Review the findings before sharing."
    else:
        level = "Low"
        summary = "Few configured privacy indicators were detected. This does not guarantee the text is safe to share."
    return {"score": score, "level": level, "summary": summary, "findings": findings,
            "characters": len(text), "words": len(text.split())}

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    submitted_text = ""
    if request.method == "POST":
        submitted_text = request.form.get("text", "")[:20000]
        if submitted_text.strip():
            result = analyze_text(submitted_text)
    return render_template("index.html", result=result, submitted_text=submitted_text)

if __name__ == "__main__":
    # Local development only. Do not expose the Flask development server to the internet.
    app.run(host="127.0.0.1", port=5000, debug=True)
