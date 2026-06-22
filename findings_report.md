# Secure Coding Review Report

## Project
Python Flask Login Application

## Tools Used
- Bandit for static application security testing
- pip-audit for dependency vulnerability scanning
- Manual code review

## Scan Results Summary

Bandit identified the following security issues in `vulnerable_app.py`:

| Finding ID | Tool ID | Vulnerability | Severity | Location | Status |
|---|---|---|---|---|---|
| F-01 | B608 | SQL Injection | Medium | Line 32 | Fixed |
| F-02 | B605 | Command Injection | High | Line 49 | Fixed |
| F-03 | B201 | Flask Debug Mode Enabled | High | Line 54 | Fixed |
| F-04 | Manual Review | Hardcoded Secret Key | Low | Line 9 | Fixed |

## Finding F-01: SQL Injection

### Vulnerable Code
```python
query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
cursor.execute(query)