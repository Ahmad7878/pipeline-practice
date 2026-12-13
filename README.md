# Pipeline Practice

- `api-practice/api_practice.py`: calls a free public API (GET and POST), works with JSON.
- `.github/workflows/scan.yml`: runs flake8 (code quality) and Bandit (security) on every push.
- Reports are emailed using credentials stored as GitHub environment secrets.