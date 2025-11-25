# Quick PowerShell runner: creates venv, installs deps, initializes DBs, opens browser and runs app
py -3 -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
py init_dbs.py
Start-Process "http://127.0.0.1:5000"
py proj.py
