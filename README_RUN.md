Quick run instructions (Windows)

1) Install Python 3 (if not already). Verify:

PowerShell / cmd:
```
py -3 --version
```

2) Create and activate a virtual environment and install requirements

PowerShell:
```powershell
py -3 -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Command Prompt (cmd.exe):
```bat
py -3 -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

3) Initialize the SQLite databases (run once from project root):

PowerShell / cmd:
```
py init_dbs.py
```

This creates `members.db`, `TLY.db`, `KANNUR.db`, `CALICUT.db` with minimal tables and demo entries.

4) Run the Flask app (dev mode):

PowerShell:
```
py proj.py
```

Command Prompt:
```
python proj.py
```

Open http://127.0.0.1:5000 in your browser.

Notes:
- If you get errors about missing tables, rerun `py init_dbs.py`.
- The app expects image files for restaurants/dishes; the demo uses placeholder names. You can add images into `static/restaurants/` and `static/dish/` matching filenames used in the DB if you want visuals.
- I can't run the server inside this environment for you, but the `init_dbs.py` and the commands above will allow you to initialize and run locally. If you want, I can also add more demo data or create placeholder images automatically.