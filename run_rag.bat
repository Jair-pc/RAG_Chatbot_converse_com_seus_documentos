@echo off
cd /d "%~dp0"
set PYTHONNOUSERSITE=1
"%~dp0venv\Scripts\streamlit.exe" run app.py
