# Quick Start Guide

## 🚀 Running the Streamlit Dashboard

### Method 1: Double-click (Easiest)
1. Double-click `run_app.bat`
2. The dashboard will open in your browser automatically
3. Press `Ctrl+C` in the terminal to stop

### Method 2: Command Line
```bash
# Option A: Use the batch file
run_app.bat

# Option B: Manual commands
venv\Scripts\activate
streamlit run app.py
```

## 🔧 Virtual Environment

### Option 1: Use Python directly (No activation needed)
```bash
# Run with 'py' command (works anywhere)
py main.py

# Or use the batch file
run_main.bat
```

### Option 2: Activate the environment (Get 'python' command)
Double-click `activate_env.bat` or run:
```bash
venv\Scripts\activate
```

After activation, you can use `python`:
```bash
# Run quick analysis (generates images)
python main.py

# Run Streamlit dashboard
python -m streamlit run app.py

# Install new packages
python -m pip install <package-name>

# Deactivate environment
deactivate
```

### Option 3: Setup 'python' alias (Advanced)
Make 'python' work anywhere in this directory:
```powershell
# Run this once in PowerShell
.\setup_alias.ps1

# Restart terminal, then use:
python main.py
```

## 📁 Project Commands

### Complete Workflow

1. **Extract data (Rust)**
   ```bash
   cd ..\rust_backend
   cargo run --release
   ```

2. **Run dashboard (Python)**
   ```bash
   cd ..\python_frontend
   run_app.bat
   ```

## 🐛 Troubleshooting

**Issue: "python not found"**
- Solution: Use `py` instead of `python`, or activate the virtual environment first

**Issue: "streamlit not found"**
- Solution: Make sure you're in the virtual environment (`venv\Scripts\activate`)
- Or reinstall: `py -m pip install -r requirements.txt`

**Issue: "File not found" in dashboard**
- Solution: Make sure Rust backend has run and generated `df_family_ids.csv`
- Check the data path in the dashboard sidebar

## 📊 Dashboard Features

- **Overview Tab**: Key metrics and statistics
- **Visualizations Tab**: Interactive charts and graphs
- **Data Explorer Tab**: Search and filter patent families
- **Export Tab**: Export data to Excel, CSV, or JSON

## 💡 Tips

- The dashboard auto-refreshes when you save changes to `app.py`
- Use the sidebar to change the data source path
- Click "Refresh Data" to reload data without restarting
- All exports are saved to the `output/` folder

---

**Happy Analyzing! 📊**
