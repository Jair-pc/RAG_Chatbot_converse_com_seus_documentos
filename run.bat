@echo off
set PYTHONNOUSERSITE=1
"%~dp0venv\Scripts\streamlit.exe" run "%~dp0myapp.py"
