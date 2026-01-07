# How to Run Python Scripts

You have several options to run Python scripts in this directory:

## 🎯 Quick Solutions

### 1. Use `py` instead of `python`
```bash
cd C:\Users\iao\Desktop\Rust\Patent_analyse\python_frontend
py main.py
```

### 2. For Git Bash (MINGW64) - Use shell scripts
```bash
# Run analysis
./run_main.sh

# Run Streamlit dashboard
./run_streamlit.sh
```

### 3. For Git Bash - Direct path to executables
```bash
# Run analysis
./venv/Scripts/python.exe main.py

# Run Streamlit
./venv/Scripts/streamlit.exe run app.py
```

### 4. Double-click batch files (PowerShell/CMD)
- **`run_main.bat`** - Run quick analysis
- **`run_app.bat`** - Run Streamlit dashboard

### 5. Activate virtual environment first
```bash
cd C:\Users\iao\Desktop\Rust\Patent_analyse\python_frontend
venv\Scripts\activate
python main.py
```

## 📋 Detailed Options

### Method 1: Use `py` (Easiest, No Setup)

Windows Python Launcher (`py`) works without activation:

```bash
# Run main analysis
py main.py

# Run Streamlit
py -m streamlit run app.py

# Install packages
py -m pip install <package>
```

**Pros:** Works immediately, no activation needed  
**Cons:** Need to type `py` instead of `python`

---

### Method 2: Activate Virtual Environment

Activate the environment to get `python` command:

```bash
# PowerShell
.\venv\Scripts\Activate.ps1

# Command Prompt (CMD)
venv\Scripts\activate.bat

# Then use 'python'
python main.py
python -m streamlit run app.py
```

**Pros:** Use `python` command, see (venv) indicator  
**Cons:** Need to activate each time

---

### Method 3: Direct Path (Always Works)

Use the full path to Python in virtual environment:

```bash
# Run main.py
.\venv\Scripts\python.exe main.py

# Run Streamlit
.\venv\Scripts\streamlit.exe run app.py
```

**Pros:** Always works, no activation needed  
**Cons:** Longer command

---

### Method 4: Batch Files (Windows Only)

Just double-click the .bat files:

- **`run_main.bat`** - Runs main.py analysis
- **`run_app.bat`** - Starts Streamlit dashboard
- **`activate_env.bat`** - Opens terminal with venv activated

**Pros:** One click, no typing  
**Cons:** Windows only

---

### Method 5: PowerShell Alias (Advanced)

Set up a permanent 'python' alias:

```powershell
# Run once
.\setup_alias.ps1

# Restart PowerShell

# Now 'python' works in this directory
python main.py
```

**Pros:** Natural `python` command  
**Cons:** PowerShell only, need to restart terminal

---

## 🆚 Comparison Table

| Method | Command | Activation Needed? | Platform |
|--------|---------|-------------------|----------|
| `py` | `py main.py` | ❌ No | Windows |
| Activate | `python main.py` | ✅ Yes | All |
| Full path | `.\venv\Scripts\python.exe main.py` | ❌ No | Windows |
| Batch file | `run_main.bat` | ❌ No | Windows |
| Alias | `python main.py` | ❌ No* | PowerShell |

*Requires one-time setup

---

## 💡 Recommended Approach

**For daily use:**
```bash
# Option A: Quick and simple
py main.py

# Option B: Activate once, use multiple times
venv\Scripts\activate
python main.py
python -m streamlit run app.py
# ... more commands
deactivate
```

**For casual use:**
- Just double-click `run_main.bat` or `run_app.bat`

---

## 🐛 Troubleshooting

**"python: command not found"**
```bash
# Solution 1: Use 'py' instead
py main.py

# Solution 2: Activate venv first
venv\Scripts\activate
python main.py

# Solution 3: Use full path
.\venv\Scripts\python.exe main.py
```

**"venv not activated" warning**
- It's just a warning, scripts will still work with `py`

**"Module not found" error**
```bash
# Make sure packages are installed in venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
```

---

## 📚 Summary

**TL;DR - Three ways to run scripts:**

1. **`py main.py`** - Works immediately
2. **Activate first** - Get `python` command
3. **Double-click .bat** - GUI way

Pick whichever is most convenient for you! 🚀
