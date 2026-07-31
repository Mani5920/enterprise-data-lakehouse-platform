# Windows and VS Code Setup

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
python -m src.generate_data
python -m src.pipeline
pytest -q
```

Docker option:

```powershell
docker compose up --build
```

Create a GitHub repository and push:

```powershell
git init
git add .
git commit -m "Initial enterprise data platform implementation"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/REPOSITORY.git
git push -u origin main
```
