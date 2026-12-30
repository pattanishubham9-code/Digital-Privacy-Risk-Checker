# PrivyCheck — Digital Privacy Risk Checker

A beginner-level B.Tech Computer Science & Engineering project built with **Python, Flask, HTML and CSS**. PrivyCheck reviews text for common personal-information patterns and provides a simple privacy-risk snapshot.

## Features

- Detects email-address patterns and phone-number-like strings.
- Detects payment-card-like number patterns.
- Flags credential-like text such as `password=...`, `token=...`, or `api_key=...`.
- Highlights address and government-ID keywords.
- Shows a simple risk score, severity, match counts, and privacy tips.
- Attractive responsive interface.
- Processes submitted text in memory; the app does not save it to a database or display matched values.

## Tech stack

- Python 3.9+
- Flask
- HTML5
- CSS3
- Regular expressions

## Project structure

```text
digital-privacy-risk-checker/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── templates/
│   └── index.html
└── static/
    └── style.css
```

## Installation and setup

1. Install Python 3.9 or newer.
2. Download or clone this repository.
3. Open a terminal in the project directory.
4. Create and activate a virtual environment (recommended).

### Windows PowerShell

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m pip install -r requirements.txt
python app.py
```

5. Open `http://127.0.0.1:5000` in your browser.
6. Paste sample text and click **Analyze privacy risk**.

## Sample input

```text
Please contact Alex at alex@example.com.
My mobile number is +91 98765 43210.
For testing only: password=DemoSecret123
```

## Sample output (illustrative)

```text
PrivyCheck — Your privacy snapshot
Risk indicator level: High
Detected indicators:
- Email address: 1 match (Medium)
- Phone number: 1 match (Medium)
- Possible API key / secret: 1 match (High)

Review and remove sensitive details before sharing.
```

The exact score and findings depend on the text entered. The application intentionally does not display the matched sensitive values.

## How it works

1. The user pastes text into the web form.
2. Flask receives the text and passes it to `analyze_text()`.
3. Python regular expressions search for configured patterns.
4. Each detected category contributes points to a capped score.
5. Flask renders a result page with findings and practical guidance.

## Limitations and responsible use

- This is an educational pattern-matching tool, not a data-loss-prevention product.
- It can produce false positives and false negatives. A phone-like sequence may not be a phone number, and sensitive information may appear in formats this project does not recognize.
- The score is a demonstration indicator, not a validated security rating.
- The app does not transmit or persist submitted text in application code. When deployed, hosting infrastructure, browser extensions, proxies, or server logs may have separate logging behaviour.
- Do not paste real passwords, API keys, payment-card numbers, or confidential personal information into demo applications.
- The Flask development server is for local learning only. Do not expose it directly to the public internet.

## Resume-ready project description

**PrivyCheck – Digital Privacy Risk Checker | Python, Flask, HTML, CSS**
- Developed a responsive web application that scans user-provided text for common personal-information patterns, including email addresses, phone numbers, and credential-like strings.
- Implemented Python regular-expression checks and a rule-based risk scoring system to categorize detected indicators by severity.
- Designed a privacy-conscious results view that reports indicator counts without displaying matched sensitive values.

## Suggested GitHub repository details

**Repository name:** `Digital-Privacy-Risk-Checker`

**Description:** `A Python and Flask web app that checks text for common personal-information exposure patterns and provides a simple privacy-risk report.`

**Topics:** `python` `flask` `cybersecurity` `privacy` `regex` `html` `css` `btech-project`

## Future improvements

- Add configurable detection rules.
- Add unit tests for pattern matching and scoring.
- Add a safe redaction preview that runs locally.
- Add multilingual labels and accessibility improvements.
