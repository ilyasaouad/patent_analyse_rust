#!/bin/bash
# Run Streamlit dashboard from Git Bash

echo "===================================="
echo "Patent Analysis Dashboard"
echo "===================================="
echo

# Run Streamlit using the virtual environment Python
./venv/Scripts/streamlit.exe run app.py

echo
echo "Dashboard stopped."
