@echo off
REM Quick runner: creates venv, installs deps, initializes DBs, opens browser and runs app
py -3 -m venv venv
call venv\Scripts\activate
pip install -r requirements.txt
py init_dbs.py
start "" "http://127.0.0.1:5000"
py proj.py
