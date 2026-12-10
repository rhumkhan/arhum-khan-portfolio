# Muhammad Arhum Khan — Flask Portfolio

A responsive, single-page personal portfolio built with Python Flask. It presents the profile information supplied for the Azure App Service + GitHub Actions CI/CD lab: summary, technical skills, internship experience, selected projects, education, certifications and contact links.

## Project structure

```text
azure-flask-cicd-lab/
├── app.py
├── requirements.txt
├── .gitignore
├── README.md
├── templates/
│   └── index.html
├── static/
│   └── styles.css
├── tests/
│   └── test_app.py
└── .github/
    └── workflows/
        └── deploy.yml
```

## Run locally on Windows (PowerShell)

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m unittest discover -s tests -v
python app.py
```

Open `http://127.0.0.1:5000` to view the portfolio and `http://127.0.0.1:5000/health` to verify the health endpoint.

## Before deploying to Azure App Service

1. Create an Azure App Service Web App using Linux and a supported Python runtime. The workflow uses Python 3.12 on the GitHub runner.
2. In App Service, add the app setting `SCM_DO_BUILD_DURING_DEPLOYMENT` with value `true` so Oryx installs `requirements.txt` during deployment.
3. Set the App Service startup command to:

   ```text
   gunicorn --bind=0.0.0.0 --timeout 600 --access-logfile - --error-logfile - app:app
   ```

4. Create a Microsoft Entra service principal with the `Website Contributor` role scoped to the individual Web App, following the lab guide.
5. Add the full service-principal JSON output as a GitHub Actions repository secret named `AZURE_CREDENTIALS`.
6. In `.github/workflows/deploy.yml`, replace `REPLACE_WITH_YOUR_AZURE_WEB_APP_NAME` with your actual App Service name.
7. Commit and push to the `main` branch to trigger the workflow.

Do not commit service-principal JSON, client secrets, publish profiles, `.env` files, or other credentials.

## Personal details to review before making the site public

The page currently displays the phone number, email address, LinkedIn URL, GitHub URL and education / experience details supplied for this portfolio. Review those details and remove any contact information you do not want publicly available before deployment.

## Workflow action versions

The workflow uses `actions/checkout@v7`, `actions/setup-python@v7`, `azure/login@v3`, and `azure/webapps-deploy@v3`. For long-lived production use, review the official release notes and consider pinning actions to verified full commit SHAs.
