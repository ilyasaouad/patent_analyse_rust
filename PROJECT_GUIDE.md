# Patent Analysis System - Complete Guide

## 📋 Table of Contents
1. [Project Overview](#project-overview)
2. [Architecture](#architecture)
3. [How It Works](#how-it-works)
4. [Complete Workflow](#complete-workflow)
5. [File Structure](#file-structure)
6. [Step-by-Step Usage](#step-by-step-usage)
7. [Troubleshooting](#troubleshooting)

---

## 📊 Project Overview

This is a **hybrid Rust + Python system** for patent family data analysis:

- **Rust Backend**: Fast data extraction from database
- **Python Frontend**: Data analysis and interactive visualization

### Why Hybrid Architecture?

- **Rust**: Performance and efficiency for database operations
- **Python**: Rich ecosystem for data analysis and visualization
- **CSV Bridge**: Simple, debuggable data transfer between components

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    Patent Database                          │
│                   (PostgreSQL/SQL)                          │
└────────────────────────┬────────────────────────────────────┘
                         │
                         │ SQL Query
                         ↓
┌─────────────────────────────────────────────────────────────┐
│                  RUST BACKEND                               │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  main.rs          → Entry point & orchestration      │  │
│  │  db_connect.rs    → Database connection setup        │  │
│  │  get_family_ids.rs→ Extract patent family IDs        │  │
│  │  query.rs         → SQL query functions              │  │
│  └──────────────────────────────────────────────────────┘  │
└────────────────────────┬────────────────────────────────────┘
                         │
                         │ Writes CSV
                         ↓
                  df_family_ids.csv
                         │
                         │ Reads CSV
                         ↓
┌─────────────────────────────────────────────────────────────┐
│                 PYTHON FRONTEND                             │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  data_loader.py   → Load & process CSV data          │  │
│  │  visualizer.py    → Create static visualizations     │  │
│  │  app.py           → Streamlit web dashboard          │  │
│  │  main.py          → Quick analysis script            │  │
│  └──────────────────────────────────────────────────────┘  │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ↓
            ┌────────────────────────────┐
            │  Outputs                   │
            │  - PNG images              │
            │  - HTML interactive charts │
            │  - Excel exports           │
            │  - Web dashboard           │
            └────────────────────────────┘
```

---

## 🔄 How It Works

### Phase 1: Data Extraction (Rust)

1. **Connect to Database**
   - Rust reads database credentials from `.env` file
   - Establishes connection using `sqlx` library

2. **Execute Query**
   - Runs SQL query to fetch patent family IDs
   - Processes results efficiently in Rust

3. **Export to CSV**
   - Writes data to `df_family_ids.csv`
   - CSV acts as bridge between Rust and Python

### Phase 2: Analysis & Visualization (Python)

1. **Load Data**
   - Python reads the CSV file
   - Loads into pandas DataFrame

2. **Analyze**
   - Calculate statistics
   - Generate insights
   - Process data for visualization

3. **Visualize**
   - Create static charts (matplotlib/seaborn)
   - Generate interactive plots (plotly)
   - Launch web dashboard (streamlit)

4. **Export**
   - Save visualizations as images
   - Export processed data to Excel
   - Generate HTML reports

---

## 📁 File Structure

```
Patent_analyse/
├── README.md                      # Main project documentation
├── PROJECT_GUIDE.md              # This file - complete guide
│
├── rust_backend/                  # Rust data extraction
│   ├── src/
│   │   ├── main.rs               # ⚙️ Entry point - runs the extraction
│   │   ├── db_connect.rs         # 🔌 Database connection logic
│   │   ├── get_family_ids.rs     # 📊 Family ID extraction logic
│   │   └── query.rs              # 🔍 SQL query functions
│   │
│   ├── Cargo.toml                # 📦 Rust dependencies & config
│   ├── .env                      # 🔐 Database credentials (SECRET)
│   └── df_family_ids.csv         # 📄 OUTPUT: Extracted data
│
└── python_frontend/               # Python analysis & visualization
    ├── src/
    │   ├── __init__.py           # 📦 Package initialization
    │   ├── data_loader.py        # 📥 Load CSV, get statistics
    │   └── visualizer.py         # 📊 Create visualizations
    │
    ├── notebooks/
    │   └── patent_analysis.ipynb # 📓 Jupyter notebook (optional)
    │
    ├── output/                    # 📂 Generated files directory
    │   ├── *.png                 # Static chart images
    │   ├── *.html                # Interactive charts
    │   └── *.xlsx                # Excel exports
    │
    ├── venv/                      # 🐍 Python virtual environment
    │   └── Scripts/              # Python executables
    │
    ├── app.py                     # 🌐 Streamlit web dashboard
    ├── main.py                    # ⚡ Quick analysis script
    │
    ├── requirements.txt           # 📋 Python dependencies
    ├── .env.example              # 📝 Environment config template
    ├── .gitignore                # 🚫 Git ignore rules
    │
    ├── run_app.bat               # 🪟 Windows: Launch dashboard
    ├── run_main.bat              # 🪟 Windows: Run analysis
    ├── run_streamlit.sh          # 🐧 Git Bash: Launch dashboard
    ├── run_main.sh               # 🐧 Git Bash: Run analysis
    ├── activate_env.bat          # 🪟 Windows: Activate venv
    │
    ├── README.md                  # Python frontend docs
    ├── QUICKSTART.md             # Quick start guide
    ├── HOW_TO_RUN.md             # Detailed run instructions
    └── GIT_BASH_GUIDE.md         # Git Bash specific guide
```

---

## 🔍 Detailed File Explanations

### Rust Backend Files

#### `src/main.rs`
**Purpose**: Entry point of the Rust application
**What it does**:
- Loads environment variables from `.env`
- Calls database connection function
- Executes family ID extraction
- Writes results to CSV

#### `src/db_connect.rs`
**Purpose**: Database connection management
**What it does**:
- Reads database credentials (host, user, password, database)
- Creates and tests database connection
- Returns connection pool for queries

#### `src/get_family_ids.rs`
**Purpose**: Core data extraction logic
**What it does**:
- Defines the SQL query to fetch family IDs
- Executes query against database
- Processes query results
- Returns data structure with family IDs

#### `src/query.rs`
**Purpose**: SQL query utilities
**What it does**:
- Defines SQL query templates
- Helper functions for query execution
- Query result processing

#### `Cargo.toml`
**Purpose**: Rust project configuration
**Contains**:
- Project metadata (name, version, authors)
- Dependencies (tokio, sqlx, csv, dotenv)
- Build settings

#### `.env`
**Purpose**: Store database credentials (KEEP SECRET!)
**Contains**:
```env
DATABASE_URL=postgresql://user:password@host:port/database
DB_HOST=localhost
DB_PORT=5432
DB_USER=your_user
DB_PASSWORD=your_password
DB_NAME=patent_db
```

#### `df_family_ids.csv`
**Purpose**: Output file containing extracted data
**Format**:
```csv
docdb_family_id
12345678
23456789
...
```

---

### Python Frontend Files

#### `src/data_loader.py`
**Purpose**: Load and process CSV data
**Functions**:
- `DataLoader.load_data()` - Load CSV into pandas DataFrame
- `DataLoader.get_summary()` - Calculate statistics
- `DataLoader.export_to_excel()` - Export to Excel

#### `src/visualizer.py`
**Purpose**: Create visualizations
**Functions**:
- `PatentVisualizer.plot_family_distribution()` - Histogram
- `PatentVisualizer.plot_top_families()` - Bar chart
- `PatentVisualizer.create_interactive_plot()` - Plotly chart
- `PatentVisualizer.plot_summary_stats()` - Overview dashboard

#### `app.py`
**Purpose**: Streamlit web dashboard
**Features**:
- Overview tab: Key metrics and statistics
- Visualizations tab: Interactive charts
- Data Explorer tab: Search and filter data
- Export tab: Download data in various formats

#### `main.py`
**Purpose**: Quick analysis script
**What it does**:
- Loads data from CSV
- Prints summary statistics
- Generates all visualizations
- Saves to `output/` folder

#### `requirements.txt`
**Purpose**: Python package dependencies
**Contains**:
```
pandas>=2.0.0
numpy>=1.24.0
matplotlib>=3.7.0
seaborn>=0.12.0
plotly>=5.14.0
streamlit>=1.28.0
python-dotenv>=1.0.0
openpyxl>=3.1.0
```

---

## 📖 Step-by-Step Usage

### Initial Setup (One-Time)

#### 1. Setup Rust Backend
```bash
cd ~/Desktop/Rust/Patent_analyse/rust_backend

# Create .env file with your database credentials
# (Copy from .env.example if available)
nano .env

# Build the project
cargo build --release
```

#### 2. Setup Python Frontend
```bash
cd ~/Desktop/Rust/Patent_analyse/python_frontend

# Create virtual environment
py -m venv venv

# Activate virtual environment
source venv/Scripts/activate  # Git Bash
# OR
venv\Scripts\activate         # PowerShell/CMD

# Install dependencies
pip install -r requirements.txt
```

---

### Daily Workflow

#### Step 1: Extract Data with Rust

```bash
cd ~/Desktop/Rust/Patent_analyse/rust_backend

# Run data extraction
cargo run --release
```

**What happens:**
1. Connects to patent database
2. Executes SQL query for family IDs
3. Writes results to `df_family_ids.csv`
4. Prints summary (e.g., "Extracted 1,234 family IDs")

**Output:** `df_family_ids.csv` file created/updated

---

#### Step 2: Analyze with Python

**Option A: Quick Analysis (Generates Images)**

```bash
cd ~/Desktop/Rust/Patent_analyse/python_frontend

# Git Bash
./run_main.sh

# PowerShell/CMD
run_main.bat

# Or directly
py main.py
```

**What happens:**
1. Loads `df_family_ids.csv`
2. Calculates statistics
3. Generates 4 visualization images
4. Exports to Excel
5. Saves everything in `output/` folder

**Output:**
- `output/summary_stats.png`
- `output/family_distribution.png`
- `output/top_20_families.png`
- `output/interactive_family_distribution.html`
- `output/family_ids_export.xlsx`

---

**Option B: Interactive Dashboard**

```bash
cd ~/Desktop/Rust/Patent_analyse/python_frontend

# Git Bash
./run_streamlit.sh

# PowerShell/CMD
run_app.bat

# Or directly
source venv/Scripts/activate
streamlit run app.py
```

**What happens:**
1. Starts web server on http://localhost:8501
2. Opens dashboard in browser
3. Loads data automatically
4. Provides interactive interface for:
   - Viewing statistics
   - Creating custom charts
   - Searching/filtering data
   - Exporting results

**To stop:** Press `Ctrl+C` in terminal

---

## 🔄 Complete Example Workflow

### Scenario: Monthly Patent Analysis

```bash
# 1. Navigate to Rust backend
cd ~/Desktop/Rust/Patent_analyse/rust_backend

# 2. Extract latest data from database
cargo run --release
# Output: "✓ Extracted 15,234 patent family IDs to df_family_ids.csv"

# 3. Navigate to Python frontend
cd ../python_frontend

# 4. Generate static analysis report
./run_main.sh
# Output: "✓ Analysis complete! Check output/ folder"

# 5. Launch interactive dashboard
./run_streamlit.sh
# Output: Dashboard opens at http://localhost:8501

# 6. In dashboard:
#    - View overview metrics
#    - Create custom visualizations
#    - Search for specific patent families
#    - Export filtered data to Excel

# 7. When done, press Ctrl+C to stop dashboard
```

---

## 🎯 Common Use Cases

### Use Case 1: Quick Statistics
```bash
cd ~/Desktop/Rust/Patent_analyse/rust_backend
cargo run --release

cd ../python_frontend
py main.py
# Check output/summary_stats.png
```

### Use Case 2: Find Top Patent Families
```bash
# Run dashboard
cd ~/Desktop/Rust/Patent_analyse/python_frontend
./run_streamlit.sh

# In browser:
# 1. Go to "Visualizations" tab
# 2. Select "Top Families"
# 3. Adjust slider to show top N families
```

### Use Case 3: Export Specific Data
```bash
# Run dashboard
./run_streamlit.sh

# In browser:
# 1. Go to "Data Explorer" tab
# 2. Search for specific family IDs
# 3. Go to "Export" tab
# 4. Choose format (Excel/CSV/JSON)
# 5. Click "Generate Export"
```

### Use Case 4: Weekly Reports
```bash
# Automated weekly analysis script
cd ~/Desktop/Rust/Patent_analyse

# Extract data
cd rust_backend && cargo run --release

# Generate report
cd ../python_frontend && py main.py

# Reports saved in output/ folder
# Email the output/*.png files to stakeholders
```

---

## 🛠️ Customization Guide

### Add New Data Fields (Rust)

**In `rust_backend/src/get_family_ids.rs`:**
```rust
// Add more fields to struct
struct PatentData {
    docdb_family_id: i64,
    appln_id: i64,          // NEW
    appln_filing_date: String, // NEW
}

// Update query
let query = "SELECT docdb_family_id, appln_id, appln_filing_date FROM patents";
```

**CSV will automatically include new columns**

### Add New Visualizations (Python)

**In `python_frontend/src/visualizer.py`:**
```python
def plot_my_custom_chart(self, save: bool = True) -> None:
    """Your custom visualization"""
    fig, ax = plt.subplots(figsize=(10, 6))
    # Your plotting code here
    if save:
        plt.savefig(self.output_dir / 'my_chart.png', dpi=300)
    plt.show()
```

**Then use in dashboard or main.py**

---

## 🐛 Troubleshooting

### Problem: Rust won't compile
```bash
# Solution: Update Rust
rustup update

# Check version
rustc --version
cargo --version
```

### Problem: Database connection fails
```bash
# Check .env file exists and has correct credentials
cd rust_backend
cat .env

# Test connection manually
psql -h HOST -U USER -d DATABASE
```

### Problem: CSV not found in Python
```bash
# Check if Rust generated the file
ls -la ../rust_backend/df_family_ids.csv

# Check path in Python
cd python_frontend
# Edit app.py or main.py if path is wrong
```

### Problem: Python packages not found
```bash
# Make sure virtual environment is activated
source venv/Scripts/activate

# Reinstall packages
pip install -r requirements.txt

# Check installation
pip list
```

### Problem: Streamlit won't start
```bash
# Git Bash: Use full path
./venv/Scripts/streamlit.exe run app.py

# Or activate environment first
source venv/Scripts/activate
streamlit run app.py
```

---

## 📚 Additional Resources

### Documentation Files
- `README.md` - Project overview
- `rust_backend/README.md` - Rust backend details
- `python_frontend/README.md` - Python frontend details
- `python_frontend/QUICKSTART.md` - Quick reference
- `python_frontend/HOW_TO_RUN.md` - Detailed run instructions
- `python_frontend/GIT_BASH_GUIDE.md` - Git Bash specific help

### Learning Resources
- **Rust**: https://www.rust-lang.org/learn
- **Pandas**: https://pandas.pydata.org/docs/
- **Streamlit**: https://docs.streamlit.io/
- **Plotly**: https://plotly.com/python/

---

## 🎓 Understanding the Data Flow

```
1. Database Query (Rust)
   ↓
2. Rust processes results
   ↓
3. Write to CSV file
   ↓
4. Python reads CSV
   ↓
5. Load into pandas DataFrame
   ↓
6. Calculate statistics
   ↓
7. Generate visualizations
   ↓
8. Display in dashboard / Save to files
```

---

## ✅ Quick Reference Commands

### Rust Backend
```bash
cargo build --release    # Build project
cargo run --release      # Extract data
cargo clean             # Clean build files
```

### Python Frontend
```bash
# Git Bash
./run_main.sh           # Quick analysis
./run_streamlit.sh      # Dashboard
source venv/Scripts/activate  # Activate venv

# PowerShell/CMD
run_main.bat            # Quick analysis
run_app.bat             # Dashboard
venv\Scripts\activate   # Activate venv

# Universal (after venv activation)
python main.py          # Quick analysis
streamlit run app.py    # Dashboard
pip install <package>   # Install package
```

---

**🎉 You're all set! Happy analyzing!**

For questions or issues, refer to the specific documentation files or the troubleshooting section above.
