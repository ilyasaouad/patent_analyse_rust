# Git Bash (MINGW64) Guide

## 🐧 Running Python in Git Bash

Git Bash uses Unix-style paths, so you need to use `.exe` extensions and forward slashes.

## 🚀 Quick Commands for Git Bash

### Method 1: Use Shell Scripts (Easiest)
```bash
# Run analysis
./run_main.sh

# Run Streamlit dashboard
./run_streamlit.sh
```

### Method 2: Direct Path to Executables
```bash
# Run main.py
./venv/Scripts/python.exe main.py

# Run Streamlit
./venv/Scripts/streamlit.exe run app.py

# Install packages
./venv/Scripts/python.exe -m pip install <package>
```

### Method 3: Activate Virtual Environment
```bash
# Activate (Git Bash style)
source venv/Scripts/activate

# Now you can use 'python' (it's actually python.exe)
python main.py
streamlit run app.py

# Deactivate
deactivate
```

## 📋 Common Commands

### Run Analysis
```bash
# Option 1: Shell script
./run_main.sh

# Option 2: Direct
./venv/Scripts/python.exe main.py

# Option 3: After activation
source venv/Scripts/activate
python main.py
```

### Run Streamlit Dashboard
```bash
# Option 1: Shell script
./run_streamlit.sh

# Option 2: Direct
./venv/Scripts/streamlit.exe run app.py

# Option 3: After activation
source venv/Scripts/activate
streamlit run app.py
```

### Install Packages
```bash
./venv/Scripts/python.exe -m pip install <package>
```

## 🆚 Git Bash vs PowerShell/CMD

| Command | PowerShell/CMD | Git Bash |
|---------|----------------|----------|
| Activate | `venv\Scripts\activate` | `source venv/Scripts/activate` |
| Python | `py main.py` | `./venv/Scripts/python.exe main.py` |
| Run script | `run_main.bat` | `./run_main.sh` |
| Path separator | `\` (backslash) | `/` (forward slash) |

## 💡 Why This Happens

- Git Bash uses Unix-style environment
- Windows `.bat` files don't work in Git Bash
- Need `.sh` scripts or direct `.exe` paths
- Virtual environment activation uses `source` instead of `call`

## 🎯 Recommended Approach for Git Bash

**Best practice:**
```bash
# Create an alias in ~/.bashrc
echo 'alias pyfrontend="cd ~/Desktop/Rust/Patent_analyse/python_frontend && source venv/Scripts/activate"' >> ~/.bashrc

# Reload
source ~/.bashrc

# Now just type:
pyfrontend
python main.py
streamlit run app.py
```

## 🐛 Troubleshooting

**"streamlit: command not found"**
```bash
# Solution 1: Use full path
./venv/Scripts/streamlit.exe run app.py

# Solution 2: Use shell script
./run_streamlit.sh

# Solution 3: Activate venv first
source venv/Scripts/activate
streamlit run app.py
```

**"Permission denied"**
```bash
# Make scripts executable
chmod +x run_main.sh
chmod +x run_streamlit.sh
```

**"python.exe: command not found"**
```bash
# Use relative path with ./
./venv/Scripts/python.exe main.py

# NOT: venv/Scripts/python.exe main.py
```

## 📚 Summary for Git Bash Users

**TL;DR:**
```bash
# Quick analysis
./run_main.sh

# Dashboard
./run_streamlit.sh

# Or activate once and use normally
source venv/Scripts/activate
python main.py
streamlit run app.py
```

---

**Pro Tip:** If you use Git Bash frequently, activate the venv and work from there! 🚀
