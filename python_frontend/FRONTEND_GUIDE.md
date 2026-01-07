# Python Frontend - Detailed Guide

## 📋 Overview

The Python frontend provides **data analysis and visualization** capabilities for patent family data extracted by the Rust backend. It offers both command-line analysis tools and an interactive web dashboard.

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────┐
│     df_family_ids.csv                       │
│     (from Rust backend)                     │
└──────────────────┬──────────────────────────┘
                   │
                   │ Read CSV
                   ↓
          ┌────────────────────┐
          │   data_loader.py   │
          │  - Load CSV        │
          │  - Statistics      │
          │  - Export Excel    │
          └─────────┬──────────┘
                    │
                    │ DataFrame
                    ↓
          ┌────────────────────┐
          │   visualizer.py    │
          │  - Charts          │
          │  - Plots           │
          │  - Graphics        │
          └─────────┬──────────┘
                    │
                    ├─────────────┬──────────────┐
                    │             │              │
                    ↓             ↓              ↓
          ┌──────────────┐  ┌──────────┐  ┌──────────┐
          │   main.py    │  │  app.py  │  │ notebook │
          │  (CLI tool)  │  │ (Dash)   │  │(optional)│
          └──────┬───────┘  └────┬─────┘  └────┬─────┘
                 │               │             │
                 ↓               ↓             ↓
        ┌─────────────────────────────────────────┐
        │         output/ folder                   │
        │  - PNG images                            │
        │  - HTML interactive charts               │
        │  - Excel exports                         │
        └──────────────────────────────────────────┘
```

---

## 📁 File Structure

```
python_frontend/
├── src/
│   ├── __init__.py              # Package initialization
│   ├── data_loader.py           # Data loading & processing
│   └── visualizer.py            # Visualization creation
│
├── notebooks/
│   └── patent_analysis.ipynb    # Jupyter notebook (optional)
│
├── output/                      # Generated outputs
│   ├── *.png                    # Static images
│   ├── *.html                   # Interactive charts
│   └── *.xlsx                   # Excel exports
│
├── venv/                        # Virtual environment
│   ├── Scripts/                 # Python executables (Windows)
│   │   ├── python.exe
│   │   ├── streamlit.exe
│   │   └── activate.bat
│   └── Lib/                     # Installed packages
│
├── app.py                       # Streamlit web dashboard
├── main.py                      # CLI analysis script
│
├── requirements.txt             # Python dependencies
├── .env.example                 # Config template
├── .gitignore                   # Git ignore rules
│
├── run_app.bat                  # Windows: Launch dashboard
├── run_main.bat                 # Windows: Run analysis
├── run_streamlit.sh             # Git Bash: Launch dashboard
├── run_main.sh                  # Git Bash: Run analysis
├── activate_env.bat             # Windows: Activate venv
│
├── README.md                    # Frontend documentation
├── FRONTEND_GUIDE.md            # This file
├── QUICKSTART.md                # Quick reference
├── HOW_TO_RUN.md                # Run instructions
└── GIT_BASH_GUIDE.md            # Git Bash help
```

---

## 🔍 Core Modules

### `src/data_loader.py`

**Purpose**: Load and process CSV data from Rust backend

**Class: `DataLoader`**

```python
class DataLoader:
    """Load and process patent family data from Rust backend"""
    
    def __init__(self, data_path: Optional[str] = None):
        """
        Initialize DataLoader
        
        Args:
            data_path: Path to CSV file (default: ../rust_backend/df_family_ids.csv)
        """
        
    def load_data(self) -> pd.DataFrame:
        """Load CSV into pandas DataFrame"""
        
    def get_summary(self) -> dict:
        """Get summary statistics"""
        
    def export_to_excel(self, output_path: str):
        """Export data to Excel"""
```

**Key Methods**:

#### 1. `load_data()`
```python
loader = DataLoader()
df = loader.load_data()
# Returns: pandas DataFrame with columns from CSV
```

**What it does**:
- Reads CSV file from Rust backend
- Validates file exists
- Loads into pandas DataFrame
- Prints confirmation message
- Returns DataFrame for analysis

#### 2. `get_summary()`
```python
summary = loader.get_summary()
# Returns: {
#   'total_records': 1234,
#   'columns': ['docdb_family_id'],
#   'unique_families': 1200,
#   'data_types': {...},
#   'memory_usage': 2.5  # MB
# }
```

**What it does**:
- Counts total records
- Lists all columns
- Counts unique values
- Shows data types
- Calculates memory usage

#### 3. `export_to_excel()`
```python
loader.export_to_excel('output/my_export.xlsx')
# Creates: Excel file with data
```

**What it does**:
- Creates output directory if needed
- Writes DataFrame to Excel
- Preserves all columns and data
- Prints confirmation

**Usage Example**:
```python
from src.data_loader import DataLoader

# Load data
loader = DataLoader(data_path='../rust_backend/df_family_ids.csv')
df = loader.load_data()

# Get statistics
summary = loader.get_summary()
print(f"Total records: {summary['total_records']}")
print(f"Unique families: {summary['unique_families']}")

# Export to Excel
loader.export_to_excel('output/export.xlsx')
```

---

### `src/visualizer.py`

**Purpose**: Create static and interactive visualizations

**Class: `PatentVisualizer`**

```python
class PatentVisualizer:
    """Create visualizations for patent family analysis"""
    
    def __init__(self, df: pd.DataFrame):
        """
        Initialize visualizer
        
        Args:
            df: DataFrame with patent data
        """
```

**Key Methods**:

#### 1. `plot_family_distribution()`
```python
visualizer = PatentVisualizer(df)
visualizer.plot_family_distribution(save=True)
```

**Creates**: Histogram showing distribution of patent family occurrences

**Output**: `output/family_distribution.png`

**What it shows**:
- X-axis: Number of occurrences
- Y-axis: Frequency (how many families)
- Useful for: Understanding data distribution

#### 2. `plot_top_families()`
```python
visualizer.plot_top_families(top_n=20, save=True)
```

**Creates**: Horizontal bar chart of top N families

**Output**: `output/top_20_families.png`

**What it shows**:
- Most frequently occurring family IDs
- Count for each family
- Useful for: Identifying important patents

#### 3. `create_interactive_plot()`
```python
fig = visualizer.create_interactive_plot(save=True)
fig.show()  # Opens in browser
```

**Creates**: Interactive Plotly chart

**Output**: `output/interactive_family_distribution.html`

**Features**:
- Hover for details
- Zoom and pan
- Can be embedded in websites
- Better for presentations

#### 4. `plot_summary_stats()`
```python
visualizer.plot_summary_stats(save=True)
```

**Creates**: 4-panel overview dashboard

**Output**: `output/summary_stats.png`

**Panels**:
1. Total records count
2. Unique families count
3. Distribution histogram
4. Top 10 families

**Usage Example**:
```python
from src.data_loader import DataLoader
from src.visualizer import PatentVisualizer

# Load data
loader = DataLoader()
df = loader.load_data()

# Create visualizations
viz = PatentVisualizer(df)
viz.plot_summary_stats()
viz.plot_family_distribution()
viz.plot_top_families(top_n=30)
viz.create_interactive_plot()

# All files saved to output/ folder
```

---

## 🎯 Applications

### `main.py` - Quick Analysis Script

**Purpose**: Command-line tool for quick analysis

**What it does**:
```
1. Load CSV from Rust backend
2. Print summary statistics to console
3. Generate all 4 visualizations
4. Export to Excel
5. Save everything to output/ folder
```

**Usage**:
```bash
# Git Bash
./run_main.sh

# PowerShell/CMD
run_main.bat

# Or directly
py main.py
```

**Output**:
```
============================================================
Patent Family Analysis - Python Frontend
============================================================

[1/3] Loading data from Rust backend...
✓ Loaded 15,234 records from df_family_ids.csv

[2/3] Generating summary statistics...

=== Data Summary ===
  total_records: 15234
  unique_families: 14890
  memory_usage: 2.34 MB

[3/3] Creating visualizations...
  → Creating summary statistics plot...
  → Creating family distribution plot...
  → Creating top families plot...
  → Creating interactive plot...

[Bonus] Exporting results to Excel...
✓ Exported to output/family_ids_export.xlsx

============================================================
✓ Analysis complete!
============================================================

Generated files:
  - output/summary_stats.png
  - output/family_distribution.png
  - output/top_20_families.png
  - output/interactive_family_distribution.html
  - output/family_ids_export.xlsx
```

**Code Structure**:
```python
def main():
    # 1. Load data
    loader = DataLoader(data_path='../rust_backend/df_family_ids.csv')
    df = loader.load_data()
    
    # 2. Display summary
    summary = loader.get_summary()
    print(summary)
    
    # 3. Create visualizations
    visualizer = PatentVisualizer(df)
    visualizer.plot_summary_stats(save=True)
    visualizer.plot_family_distribution(save=True)
    visualizer.plot_top_families(top_n=20, save=True)
    visualizer.create_interactive_plot(save=True)
    
    # 4. Export results
    loader.export_to_excel('output/family_ids_export.xlsx')
    
    print("✓ Analysis complete!")

if __name__ == "__main__":
    main()
```

---

### `app.py` - Streamlit Web Dashboard

**Purpose**: Interactive web-based analysis interface

**Features**:

#### 1. **Overview Tab** 📈
- Key metrics cards (total records, unique families, etc.)
- Statistics table (mean, median, std dev)
- Top 5 patent families

#### 2. **Visualizations Tab** 📊
- Family distribution histogram (adjustable bins)
- Top N families chart (adjustable N)
- Interactive Plotly chart
- Heatmap by ID range

#### 3. **Data Explorer Tab** 🔍
- Search by family ID
- Filter to show only duplicates
- Sortable data table
- Quick statistics on filtered data

#### 4. **Export Tab** 📥
- Export to Excel (.xlsx)
- Export to CSV (.csv)
- Export to JSON (.json)
- Include summary statistics option

**Usage**:
```bash
# Git Bash
./run_streamlit.sh

# PowerShell/CMD
run_app.bat

# Or directly (after activation)
streamlit run app.py
```

**Access**: Opens automatically at http://localhost:8501

**Code Structure**:
```python
# Page configuration
st.set_page_config(
    page_title="Patent Family Analysis",
    page_icon="📊",
    layout="wide"
)

# Sidebar configuration
with st.sidebar:
    data_path = st.text_input("Data Path", value="...")
    if st.button("🔄 Refresh Data"):
        st.cache_data.clear()

# Load data with caching
@st.cache_data
def load_patent_data(data_path):
    loader = DataLoader(data_path)
    df = loader.load_data()
    summary = loader.get_summary()
    return df, summary

# Main content with tabs
tabs = st.tabs(["📈 Overview", "📊 Visualizations", "🔍 Data Explorer", "📥 Export"])

with tabs[0]:  # Overview
    # Metrics, statistics, top families
    
with tabs[1]:  # Visualizations
    # Interactive charts
    
with tabs[2]:  # Data Explorer
    # Search and filter
    
with tabs[3]:  # Export
    # Export options
```

**Key Features**:

1. **Data Caching**: Loads data once, reuses for all tabs
2. **Real-time Updates**: Changes reflect immediately
3. **Interactive Controls**: Sliders, dropdowns, search boxes
4. **Responsive Layout**: Works on different screen sizes
5. **Export Functionality**: Download results directly

---

## 🛠️ Helper Scripts

### For Windows (PowerShell/CMD)

#### `run_app.bat`
```batch
@echo off
venv\Scripts\streamlit.exe run app.py
pause
```
**Usage**: Double-click to launch dashboard

#### `run_main.bat`
```batch
@echo off
venv\Scripts\python.exe main.py
pause
```
**Usage**: Double-click to run analysis

#### `activate_env.bat`
```batch
@echo off
call venv\Scripts\activate.bat
cmd /k
```
**Usage**: Opens terminal with venv activated

---

### For Git Bash (MINGW64)

#### `run_streamlit.sh`
```bash
#!/bin/bash
./venv/Scripts/streamlit.exe run app.py
```
**Usage**: `./run_streamlit.sh`

#### `run_main.sh`
```bash
#!/bin/bash
./venv/Scripts/python.exe main.py
```
**Usage**: `./run_main.sh`

---

## 📦 Dependencies

### `requirements.txt`

```txt
# Data Analysis
pandas>=2.0.0          # DataFrames and data manipulation
numpy>=1.24.0          # Numerical computations

# Visualization
matplotlib>=3.7.0      # Static plots
seaborn>=0.12.0        # Statistical visualizations
plotly>=5.14.0         # Interactive charts

# Web Dashboard
streamlit>=1.28.0      # Web interface

# Utilities
python-dotenv>=1.0.0   # Environment variables
openpyxl>=3.1.0        # Excel file support
```

**Installation**:
```bash
pip install -r requirements.txt
```

**Purpose of Each**:

- **pandas**: Core data manipulation (DataFrames, CSV reading, statistics)
- **numpy**: Numerical operations (arrays, math functions)
- **matplotlib**: Create static charts (PNG, PDF)
- **seaborn**: Beautiful statistical plots (built on matplotlib)
- **plotly**: Interactive web-based visualizations
- **streamlit**: Build web dashboard without HTML/CSS/JS
- **python-dotenv**: Load configuration from .env file
- **openpyxl**: Read/write Excel files (.xlsx format)

---

## 🔄 Data Flow

### Detailed Process Flow

```
START
  │
  ├─→ [1] main.py or app.py starts
  │
  ├─→ [2] DataLoader initialized
  │         └─→ Reads path to CSV (default: ../rust_backend/df_family_ids.csv)
  │
  ├─→ [3] load_data() called
  │         ├─→ Checks if file exists
  │         ├─→ Reads CSV with pandas.read_csv()
  │         ├─→ Returns DataFrame
  │         └─→ Prints confirmation
  │
  ├─→ [4] get_summary() called (optional)
  │         ├─→ Counts records
  │         ├─→ Counts unique values
  │         ├─→ Calculates memory
  │         └─→ Returns dictionary
  │
  ├─→ [5] PatentVisualizer initialized with DataFrame
  │
  ├─→ [6] Visualization methods called
  │         ├─→ plot_summary_stats()
  │         │     └─→ Creates 4-panel figure → saves PNG
  │         │
  │         ├─→ plot_family_distribution()
  │         │     └─→ Creates histogram → saves PNG
  │         │
  │         ├─→ plot_top_families()
  │         │     └─→ Creates bar chart → saves PNG
  │         │
  │         └─→ create_interactive_plot()
  │               └─→ Creates Plotly figure → saves HTML
  │
  ├─→ [7] export_to_excel() called (optional)
  │         └─→ Writes DataFrame to Excel → saves XLSX
  │
  └─→ [8] Results available in output/ folder
  
END
```

---

## 🚀 Usage Guide

### Quick Start

```bash
# 1. Ensure Rust backend has run
cd ~/Desktop/Rust/Patent_analyse/rust_backend
cargo run --release

# 2. Run Python analysis
cd ../python_frontend
./run_main.sh

# 3. View results
ls output/
```

### Daily Workflow

#### Scenario 1: Generate Report
```bash
# Quick analysis with all visualizations
cd ~/Desktop/Rust/Patent_analyse/python_frontend
py main.py

# Results in output/ folder
# Email the PNG files to stakeholders
```

#### Scenario 2: Interactive Exploration
```bash
# Launch dashboard
cd ~/Desktop/Rust/Patent_analyse/python_frontend
./run_streamlit.sh

# Browser opens to http://localhost:8501
# Explore data interactively
# Export custom views
```

#### Scenario 3: Custom Analysis
```python
# Create your own script: my_analysis.py
from src.data_loader import DataLoader
from src.visualizer import PatentVisualizer
import pandas as pd

# Load data
loader = DataLoader()
df = loader.load_data()

# Custom analysis
top_100 = df['docdb_family_id'].value_counts().head(100)
print(f"Top 100 families represent {top_100.sum()} records")

# Custom visualization
viz = PatentVisualizer(df)
viz.plot_top_families(top_n=50)  # Show top 50 instead of 20
```

---

## ⚙️ Configuration

### Environment Variables

**`.env.example`**:
```env
# Path to Rust backend data
RUST_DATA_PATH=../rust_backend/df_family_ids.csv

# Output directory for visualizations
OUTPUT_DIR=./output
```

**Usage in code**:
```python
import os
from dotenv import load_dotenv

load_dotenv()

data_path = os.getenv('RUST_DATA_PATH', '../rust_backend/df_family_ids.csv')
output_dir = os.getenv('OUTPUT_DIR', './output')
```

---

## 📊 Customization

### Add Custom Visualization

**In `src/visualizer.py`**:
```python
def plot_my_custom_chart(self, save: bool = True) -> None:
    """Create custom visualization"""
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Your custom plotting code
    family_counts = self.df['docdb_family_id'].value_counts()
    ax.plot(family_counts.values, marker='o')
    ax.set_title('Custom Chart')
    ax.set_xlabel('Rank')
    ax.set_ylabel('Count')
    
    if save:
        output_path = self.output_dir / 'custom_chart.png'
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        print(f"✓ Saved: {output_path}")
    
    plt.show()
```

**Use in main.py**:
```python
visualizer.plot_my_custom_chart()
```

### Add Dashboard Tab

**In `app.py`**:
```python
tabs = st.tabs([
    "📈 Overview", 
    "📊 Visualizations", 
    "🔍 Data Explorer", 
    "📥 Export",
    "🎯 Custom"  # NEW TAB
])

with tabs[4]:  # Custom tab
    st.header("🎯 Custom Analysis")
    
    # Your custom content
    threshold = st.slider("Select threshold", 1, 100, 10)
    filtered = df[df['docdb_family_id'].value_counts() > threshold]
    st.write(f"Families with more than {threshold} occurrences: {len(filtered)}")
```

### Modify Data Processing

**In `src/data_loader.py`**:
```python
def load_data_with_filter(self, min_occurrences: int = 1) -> pd.DataFrame:
    """Load data and filter by occurrences"""
    df = self.load_data()
    
    # Count occurrences
    counts = df['docdb_family_id'].value_counts()
    
    # Filter families with at least N occurrences
    valid_families = counts[counts >= min_occurrences].index
    filtered_df = df[df['docdb_family_id'].isin(valid_families)]
    
    print(f"Filtered from {len(df)} to {len(filtered_df)} records")
    return filtered_df
```

---

## 🐛 Troubleshooting

### Problem: "Module not found"
```bash
# Make sure virtual environment is activated
source venv/Scripts/activate  # Git Bash
venv\Scripts\activate         # PowerShell/CMD

# Reinstall packages
pip install -r requirements.txt

# Verify installation
pip list
```

### Problem: "File not found: df_family_ids.csv"
```bash
# Check if Rust backend has run
ls ../rust_backend/df_family_ids.csv

# If missing, run Rust backend
cd ../rust_backend
cargo run --release

# Check path in Python code
# Update if CSV is in different location
```

### Problem: "Streamlit command not found"
```bash
# Git Bash: Use full path
./venv/Scripts/streamlit.exe run app.py

# Or activate environment first
source venv/Scripts/activate
streamlit run app.py
```

### Problem: Plots not showing
```bash
# For scripts: Plots saved to output/ folder
ls output/

# For notebooks: Add %matplotlib inline
%matplotlib inline

# For dashboard: Should show automatically in browser
```

### Problem: Dashboard shows old data
```bash
# Click "Refresh Data" button in sidebar
# Or restart Streamlit
# Ctrl+C to stop, then restart with ./run_streamlit.sh
```

---

## 📈 Performance Tips

### 1. Cache Data Loading
```python
@st.cache_data  # Streamlit
def load_data():
    # Data loaded once and cached
    return DataLoader().load_data()
```

### 2. Optimize DataFrame Operations
```python
# Fast: Vectorized operations
df['doubled'] = df['docdb_family_id'] * 2

# Slow: Loop-based operations
for idx, row in df.iterrows():
    df.at[idx, 'doubled'] = row['docdb_family_id'] * 2
```

### 3. Limit Data for Testing
```python
# Load only first 1000 rows for testing
df = pd.read_csv('data.csv', nrows=1000)
```

### 4. Use Appropriate Data Types
```python
# Convert to int32 if values are small
df['docdb_family_id'] = df['docdb_family_id'].astype('int32')
# Saves memory compared to int64
```

---

## 📚 Additional Resources

### Documentation
- **Pandas**: https://pandas.pydata.org/docs/
- **Matplotlib**: https://matplotlib.org/stable/contents.html
- **Plotly**: https://plotly.com/python/
- **Streamlit**: https://docs.streamlit.io/

### Tutorials
- **Pandas Tutorial**: https://pandas.pydata.org/docs/user_guide/10min.html
- **Streamlit Tutorial**: https://docs.streamlit.io/library/get-started

---

## ✅ Quick Command Reference

```bash
# Setup (one-time)
py -m venv venv
source venv/Scripts/activate
pip install -r requirements.txt

# Run analysis
py main.py                          # Or ./run_main.sh
streamlit run app.py                # Or ./run_streamlit.sh

# Development
pip install <package>               # Add new package
pip freeze > requirements.txt       # Update requirements
pip list                           # Show installed packages

# Virtual environment
source venv/Scripts/activate        # Activate (Git Bash)
venv\Scripts\activate              # Activate (PowerShell/CMD)
deactivate                         # Deactivate
```

---

**🎉 Python Frontend Guide Complete!**

For Rust backend details, see `rust_backend/BACKEND_GUIDE.md`
For overall project guide, see `PROJECT_GUIDE.md`
