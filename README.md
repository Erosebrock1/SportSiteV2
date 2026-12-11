# SportSiteV2

A Flask sports site for Minnesota teams with admin features.

## Features
- Home page
- Teams page with form to add teams (including logo upload)
- Admin page to view, edit, and delete teams
- Database storage with SQLAlchemy

## Setup

1. Clone the repo
   ```bash
   git clone https://github.com/Erosebrock1/SportSiteV2.git
   cd SportSiteV2
   ```

2. Create and activate a virtual environment
   ```powershell
   py -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

3. Install requirements
   ```powershell
   pip install -r requirements.txt
   ```

4. Run the site
   ```powershell
   flask run --debug
   ```

5. Open in browser
   ```
   http://127.0.0.1:5000
   ```

## Pages
- `/` — Home
- `/teams` — View and add teams
- `/admin/teams` — Admin panel

## Notes
- Team images go in `static/images/`
- Database file is created automatically in `instance/`
