# Patent Analysis System - Step-by-Step User Guide

## 📚 Table of Contents
1. [First-Time Setup](#first-time-setup)
2. [Daily Workflow](#daily-workflow)
3. [Common Tasks](#common-tasks)
4. [Advanced Usage](#advanced-usage)
5. [Troubleshooting](#troubleshooting)

---

## 🎯 First-Time Setup

### Prerequisites

Before starting, ensure you have:
- ✅ Rust installed (`rustc --version`)
- ✅ Python 3.11+ installed (`py --version`)
- ✅ Git Bash or PowerShell/CMD terminal
- ✅ Database access credentials

---

### Step 1: Setup Rust Backend

#### 1.1 Navigate to Rust Backend
```bash
cd ~/Desktop/Rust/Patent_analyse/rust_backend
```

#### 1.2 Create Environment File
```bash
# Create .env file
touch .env

# Edit with your favorite editor
nano .env
# OR
notepad .env
```

#### 1.3 Add Database Credentials
```env
DATABASE_URL=postgresql://username:password@host:port/database

# Example:
DATABASE_URL=postgresql://patent_user:mypassword@localhost:5432/patstat
```

**⚠️ Important**: Replace with your actual credentials!

#### 1.4 Build the Project
```bash
# First build (takes a few minutes)
cargo build --release
```

**Expected Output**:
```
   Compiling tokio v1.35.0
   Compiling sqlx v0.7.0
   ...
   Compiling rust_backend v0.1.0
    Finished release [optimized] target(s) in 2m 34s
```

#### 1.5 Test the Connection
```bash
# Run the extraction
cargo run --release
```

**Expected Output**:
```
✓ Connected to database
✓ Extracted 15,234 patent family IDs
✓ Written to df_family_ids.csv
```

**✅ Rust Backend Setup Complete!**

---

### Step 2: Setup Python Frontend

#### 2.1 Navigate to Python Frontend
```bash
cd ~/Desktop/Rust/Patent_analyse/python_frontend
```

#### 2.2 Create Virtual Environment
```bash
# Create virtual environment
py -m venv venv
```

**Expected Output**:
```
Creating virtual environment...
(Takes ~30 seconds)
```

#### 2.3 Activate Virtual Environment

**Git Bash**:
```bash
source venv/Scripts/activate
```

**PowerShell/CMD**:
```powershell
venv\Scripts\activate
```

**You should see**: `(venv)` appears in your prompt

#### 2.4 Install Dependencies
```bash
# Upgrade pip first
python -m pip install --upgrade pip

# Install all required packages
pip install -r requirements.txt
```

**Expected Output**:
```
Collecting pandas>=2.0.0
  Downloading pandas-2.0.3...
Installing collected packages: numpy, pandas, matplotlib...
Successfully installed 15 packages
```

**⏱️ Time**: ~2-3 minutes

#### 2.5 Verify Installation
```bash
# Check installed packages
pip list
```

**You should see**:
- pandas
- numpy
- matplotlib
- seaborn
- plotly
- streamlit
- python-dotenv
- openpyxl

#### 2.6 Test Python Frontend
```bash
# Test quick analysis
python main.py
```

**Expected Output**:
```
============================================================
Patent Family Analysis - Python Frontend
============================================================

[1/3] Loading data from Rust backend...
✓ Loaded 15,234 records from df_family_ids.csv

[2/3] Generating summary statistics...
...
[3/3] Creating visualizations...
...
✓ Analysis complete!
```

**Check Output Folder**:
```bash
ls output/
```

**You should see**:
- summary_stats.png
- family_distribution.png
- top_20_families.png
- interactive_family_distribution.html
- family_ids_export.xlsx

**✅ Python Frontend Setup Complete!**

---

### Step 3: Verify Everything Works

#### 3.1 Test Complete Pipeline
```bash
# 1. Extract data with Rust
cd ~/Desktop/Rust/Patent_analyse/rust_backend
cargo run --release

# 2. Analyze with Python
cd ../python_frontend
python main.py

# 3. Check results
ls output/
```

#### 3.2 Test Dashboard
```bash
# Launch Streamlit dashboard
cd ~/Desktop/Rust/Patent_analyse/python_frontend

# Git Bash
./run_streamlit.sh

# PowerShell/CMD
run_app.bat
```

**Dashboard should open at**: http://localhost:8501

**✅ Setup Complete! You're ready to go!**

---

## 📅 Daily Workflow

### Standard Analysis Process

#### Step 1: Extract Fresh Data
```bash
cd ~/Desktop/Rust/Patent_analyse/rust_backend
cargo run --release
```

**Output**: New `df_family_ids.csv` with latest data

**⏱️ Time**: 10 seconds - 2 minutes (depends on data size)

---

#### Step 2: Choose Your Analysis Method

**Option A: Quick Report (Automated)**
```bash
cd ~/Desktop/Rust/Patent_analyse/python_frontend

# Git Bash
./run_main.sh

# PowerShell/CMD
run_main.bat

# Or directly
py main.py
```

**Output**: All visualizations in `output/` folder

**⏱️ Time**: 5-15 seconds

**Use when**: You need a quick standard report

---

**Option B: Interactive Dashboard (Exploratory)**
```bash
cd ~/Desktop/Rust/Patent_analyse/python_frontend

# Git Bash
./run_streamlit.sh

# PowerShell/CMD
run_app.bat
```

**Output**: Web dashboard at http://localhost:8501

**Use when**: You want to explore data interactively

---

#### Step 3: View and Share Results

**For Quick Report**:
```bash
# View generated files
cd ~/Desktop/Rust/Patent_analyse/python_frontend/output
ls

# Open in default viewer
start summary_stats.png                    # Windows CMD
open summary_stats.png                     # macOS
xdg-open summary_stats.png                # Linux

# Open interactive HTML
start interactive_family_distribution.html
```

**For Dashboard**:
- Use the Export tab to download custom reports
- Take screenshots of interesting findings
- Export filtered data to Excel

---

## 🎯 Common Tasks

### Task 1: Generate Weekly Report

**Goal**: Create a standard weekly analysis report

```bash
# 1. Extract latest data
cd ~/Desktop/Rust/Patent_analyse/rust_backend
cargo run --release

# 2. Generate visualizations
cd ../python_frontend
py main.py

# 3. Results are in output/ folder
# Email these files to stakeholders:
# - output/summary_stats.png
# - output/top_20_families.png
# - output/family_ids_export.xlsx
```

**⏱️ Total Time**: ~1 minute

---

### Task 2: Find Top Patent Families

**Method 1: Using Dashboard**
```bash
# 1. Launch dashboard
cd ~/Desktop/Rust/Patent_analyse/python_frontend
./run_streamlit.sh

# 2. In browser:
#    - Go to "Visualizations" tab
#    - Select "Top Families"
#    - Adjust slider to see top N families
#    - Use "Export" tab to download results
```

**Method 2: Using Python Script**
```python
# Create: find_top_families.py
from src.data_loader import DataLoader

loader = DataLoader()
df = loader.load_data()

# Get top 50 families
top_families = df['docdb_family_id'].value_counts().head(50)

print("Top 50 Patent Families:")
for family_id, count in top_families.items():
    print(f"Family {family_id}: {count} occurrences")

# Export to CSV
top_families.to_csv('output/top_50_families.csv')
```

```bash
# Run the script
py find_top_families.py
```

---

### Task 3: Search for Specific Patent Family

**Using Dashboard**:
```bash
# 1. Launch dashboard
./run_streamlit.sh

# 2. Go to "Data Explorer" tab

# 3. In search box, enter family ID:
#    Example: 12345678

# 4. View results and export if needed
```

**Using Python**:
```python
# Create: search_family.py
from src.data_loader import DataLoader

loader = DataLoader()
df = loader.load_data()

# Search for specific family
family_id = 12345678
results = df[df['docdb_family_id'] == family_id]

print(f"Found {len(results)} occurrences of family {family_id}")
print(results)
```

---

### Task 4: Export Data to Excel

**Method 1: Automated (main.py)**
```bash
# Run main.py - automatically exports
py main.py

# Excel file created at: output/family_ids_export.xlsx
```

**Method 2: Dashboard**
```bash
# 1. Launch dashboard
./run_streamlit.sh

# 2. Go to "Export" tab

# 3. Select "Excel (.xlsx)"

# 4. Click "Generate Export"

# 5. File saved to output/patent_export.xlsx
```

**Method 3: Custom Python**
```python
from src.data_loader import DataLoader

loader = DataLoader()
df = loader.load_data()

# Export with custom name
loader.export_to_excel('output/my_custom_export.xlsx')
```

---

### Task 5: Compare Two Time Periods

**Prerequisites**: Rust backend modified to include dates

```bash
# 1. Extract data for Period 1
cd ~/Desktop/Rust/Patent_analyse/rust_backend
cargo run --release
mv df_family_ids.csv df_period1.csv

# 2. Extract data for Period 2 (adjust query in Rust)
# (Modify src/get_family_ids.rs to filter by date)
cargo run --release
mv df_family_ids.csv df_period2.csv

# 3. Compare in Python
cd ../python_frontend
```

Create `compare_periods.py`:
```python
import pandas as pd

# Load both periods
df1 = pd.read_csv('../rust_backend/df_period1.csv')
df2 = pd.read_csv('../rust_backend/df_period2.csv')

# Compare
print(f"Period 1: {len(df1)} records")
print(f"Period 2: {len(df2)} records")
print(f"Growth: {len(df2) - len(df1)} records")

# Find new families in Period 2
new_families = set(df2['docdb_family_id']) - set(df1['docdb_family_id'])
print(f"New families: {len(new_families)}")
```

```bash
py compare_periods.py
```

---

### Task 6: Create Custom Visualization

Create `custom_viz.py`:
```python
from src.data_loader import DataLoader
import matplotlib.pyplot as plt

# Load data
loader = DataLoader()
df = loader.load_data()

# Custom analysis
family_counts = df['docdb_family_id'].value_counts()

# Custom visualization - Cumulative distribution
cumulative = family_counts.cumsum()
percentage = (cumulative / cumulative.iloc[-1]) * 100

plt.figure(figsize=(12, 6))
plt.plot(percentage.values)
plt.title('Cumulative Distribution of Patent Families')
plt.xlabel('Number of Families')
plt.ylabel('Percentage of Total Records (%)')
plt.grid(True, alpha=0.3)
plt.savefig('output/cumulative_distribution.png', dpi=300)
print("✓ Saved: output/cumulative_distribution.png")
```

```bash
py custom_viz.py
```

---

## 🚀 Advanced Usage

### Automate Daily Extraction

**Create**: `daily_extraction.sh` (Git Bash)
```bash
#!/bin/bash

# Daily extraction script
DATE=$(date +%Y%m%d)

# Extract data
cd ~/Desktop/Rust/Patent_analyse/rust_backend
cargo run --release

# Backup CSV with date
cp df_family_ids.csv "backups/df_family_ids_${DATE}.csv"

# Generate report
cd ../python_frontend
py main.py

# Archive output
cd output
tar -czf "report_${DATE}.tar.gz" *.png *.xlsx *.html

echo "✓ Daily extraction complete for ${DATE}"
```

**Schedule with cron** (Linux/macOS):
```bash
# Edit crontab
crontab -e

# Add line (runs daily at 6 AM)
0 6 * * * /home/user/Desktop/Rust/Patent_analyse/daily_extraction.sh
```

**Schedule with Task Scheduler** (Windows):
```powershell
# Create scheduled task
schtasks /create /tn "Patent Daily Extract" /tr "C:\Users\iao\Desktop\Rust\Patent_analyse\daily_extraction.bat" /sc daily /st 06:00
```

---

### Batch Processing Multiple Queries

Create `batch_process.py`:
```python
from src.data_loader import DataLoader
from src.visualizer import PatentVisualizer
import subprocess

queries = [
    ("all_families", "SELECT * FROM tls201_appln"),
    ("recent_families", "SELECT * FROM tls201_appln WHERE year >= 2020"),
    ("us_families", "SELECT * FROM tls201_appln WHERE country = 'US'")
]

for name, query in queries:
    print(f"\nProcessing: {name}")
    
    # Update Rust query (would need to modify Rust code)
    # Then run extraction
    subprocess.run(["cargo", "run", "--release"], 
                   cwd="../rust_backend")
    
    # Analyze
    loader = DataLoader()
    df = loader.load_data()
    
    # Create visualizations
    viz = PatentVisualizer(df)
    viz.plot_summary_stats(save=True)
    
    # Rename output
    import os
    os.rename("output/summary_stats.png", 
              f"output/{name}_summary.png")
    
    print(f"✓ Completed: {name}")
```

---

### Integration with Other Tools

**Export to R**:
```python
# In Python
from src.data_loader import DataLoader

loader = DataLoader()
df = loader.load_data()

# Export to CSV for R
df.to_csv('output/for_r_analysis.csv', index=False)
```

```r
# In R
data <- read.csv("output/for_r_analysis.csv")
summary(data)
```

**Export to Tableau**:
```python
# Python exports to CSV/Excel
loader.export_to_excel('output/for_tableau.xlsx')

# Open in Tableau Desktop
# File > Open > output/for_tableau.xlsx
```

---

## 🐛 Troubleshooting

### Problem: Rust Build Fails

**Symptom**:
```
error: could not compile `rust_backend`
```

**Solutions**:

1. **Update Rust**:
```bash
rustup update
rustc --version
```

2. **Clean and rebuild**:
```bash
cargo clean
cargo build --release
```

3. **Check dependencies in Cargo.toml**:
```bash
cargo check
```

---

### Problem: Database Connection Fails

**Symptom**:
```
Error: Failed to connect to database
```

**Solutions**:

1. **Verify .env file**:
```bash
cd rust_backend
cat .env
```

2. **Test connection manually**:
```bash
psql -h your_host -U your_user -d your_database
```

3. **Check credentials**:
- Host correct?
- Port open?
- Username/password correct?
- Database exists?

4. **Test network connectivity**:
```bash
ping your_database_host
telnet your_host 5432
```

---

### Problem: CSV File Not Found

**Symptom**:
```
FileNotFoundError: df_family_ids.csv
```

**Solutions**:

1. **Run Rust backend first**:
```bash
cd rust_backend
cargo run --release
ls -la df_family_ids.csv
```

2. **Check file path in Python**:
```python
# In main.py or app.py
loader = DataLoader(data_path='../rust_backend/df_family_ids.csv')
```

3. **Use absolute path**:
```python
loader = DataLoader(data_path='C:/Users/iao/Desktop/Rust/Patent_analyse/rust_backend/df_family_ids.csv')
```

---

### Problem: Python Package Not Found

**Symptom**:
```
ModuleNotFoundError: No module named 'pandas'
```

**Solutions**:

1. **Activate virtual environment**:
```bash
source venv/Scripts/activate  # Git Bash
```

2. **Reinstall packages**:
```bash
pip install -r requirements.txt
```

3. **Verify installation**:
```bash
pip list | grep pandas
```

---

### Problem: Streamlit Won't Start

**Symptom**:
```
bash: streamlit: command not found
```

**Solutions**:

**Git Bash**:
```bash
# Use full path
./venv/Scripts/streamlit.exe run app.py

# Or use shell script
./run_streamlit.sh
```

**PowerShell/CMD**:
```bash
# Use batch file
run_app.bat

# Or activate venv first
venv\Scripts\activate
streamlit run app.py
```

---

### Problem: Visualizations Not Appearing

**Symptom**: No PNG files in output folder

**Solutions**:

1. **Check output folder exists**:
```bash
mkdir -p output
```

2. **Run with save=True**:
```python
visualizer.plot_summary_stats(save=True)  # Note: save=True
```

3. **Check for errors**:
```bash
py main.py 2>&1 | tee output.log
# Review output.log for errors
```

---

### Problem: Dashboard Shows Old Data

**Symptom**: Dashboard doesn't reflect new CSV data

**Solutions**:

1. **Click "Refresh Data" in sidebar**

2. **Restart Streamlit**:
```bash
# Press Ctrl+C
# Then restart
./run_streamlit.sh
```

3. **Clear Streamlit cache**:
```bash
# In dashboard, press 'c' key
# Or add to code:
st.cache_data.clear()
```

---

## ✅ Quick Reference

### Complete Workflow Commands

```bash
# Setup (one-time)
cd ~/Desktop/Rust/Patent_analyse/rust_backend
cargo build --release
cd ../python_frontend
py -m venv venv
source venv/Scripts/activate
pip install -r requirements.txt

# Daily workflow
cd ~/Desktop/Rust/Patent_analyse/rust_backend
cargo run --release

cd ../python_frontend
py main.py                    # Quick report
# OR
./run_streamlit.sh           # Dashboard
```

---

### File Locations

```
Generated files:
  python_frontend/output/*.png          # Visualizations
  python_frontend/output/*.html         # Interactive charts
  python_frontend/output/*.xlsx         # Excel exports

Data files:
  rust_backend/df_family_ids.csv        # Extracted data

Configuration:
  rust_backend/.env                     # Database credentials
  python_frontend/venv/                 # Python packages
```

---

## 🎓 Next Steps

After mastering the basics:

1. **Customize Rust Queries** - Extract more fields
2. **Add Custom Visualizations** - Create domain-specific charts
3. **Automate Workflows** - Schedule daily/weekly runs
4. **Integrate with Other Tools** - R, Tableau, Power BI
5. **Build Advanced Dashboards** - Add more features to Streamlit app

---

**🎉 You're now ready to use the Patent Analysis System!**

For detailed technical information:
- See `PROJECT_GUIDE.md` for architecture overview
- See `rust_backend/BACKEND_GUIDE.md` for Rust details
- See `python_frontend/FRONTEND_GUIDE.md` for Python details

Happy analyzing! 📊🚀
