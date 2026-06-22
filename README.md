# CodeAlpha_SecureCodingReview

## Description

The Secure Coding Review Tool is a Python-based web application that helps identify common security issues in source code.

Users can paste Python code into the application, and the tool scans it for insecure coding patterns. It provides security findings, severity levels, descriptions, and recommendations to improve code security.

This project helps developers understand secure coding practices and supports early detection of common vulnerabilities during development.

## Features

- Web-based secure code review interface
- Analyze Python source code
- Detect hardcoded passwords and secrets
- Detect use of `eval()` function
- Detect use of `exec()` function
- Detect unsafe SQL query construction
- Detect insecure `pickle` usage
- Detect risky `os.system()` commands
- Show severity level for each issue
- Provide security recommendations
- Display analysis results in a dashboard

## Technologies Used

- Python
- Flask
- HTML
- CSS
- JavaScript
- Regular Expressions

## Project Structure

```text
CodeAlpha_SecureCodingReview/
│
├── secure_app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── templates/
│   └── index.html
│
└── static/
    ├── style.css
    └── script.js
