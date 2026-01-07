# Patent Analysis System - Complete File Reference

## 📋 Overview

This document provides a detailed description of **every file** in the Patent Analysis System, explaining its purpose, contents, and how it fits into the overall architecture.

---

## 🗂️ Project Structure Overview

```
Patent_analyse/
├── 📄 README.md
├── 📄 PROJECT_GUIDE.md
├── 📄 STEP_BY_STEP_GUIDE.md
├── 📄 FILE_REFERENCE.md (this file)
│
├── 📁 rust_backend/
│   ├── 📁 src/
│   ├── 📁 target/
│   ├── 📄 Cargo.toml
│   ├── 📄 Cargo.lock
│   ├── 📄 .env
│   ├── 📄 BACKEND_GUIDE.md
│   └── 📄 df_family_ids.csv
│
└── 📁 python_frontend/
    ├── 📁 src/
    ├── 📁 notebooks/
    ├── 📁 output/
    ├── 📁 venv/
    ├── 📄 app.py
    ├── 📄 main.py
    ├── 📄 requirements.txt
    ├── 📄 FRONTEND_GUIDE.md
    └── (helper scripts and docs)
```

---

## 📚 Root Directory Files

### `README.md`
**Location**: `/Patent_analyse/README.md`

**Purpose**: Main project documentation and entry point

**Contains**:
- Project overview and architecture
- Quick start instructions
- Technology stack explanation
- Links to detailed documentation

**Who uses it**: 
- New users getting started
- Developers understanding the project structure

**When to read**: First time using the project

---

### `PROJECT_GUIDE.md`
**Location**: `/Patent_analyse/PROJECT_GUIDE.md`

**Purpose**: Comprehensive technical guide covering entire system

**Contains**:
- Detailed architecture diagrams
- Complete data flow explanation
- File structure with descriptions
- Workflow examples
- Customization instructions
- Troubleshooting tips

**Who uses it**: 
- Developers modifying the system
- Technical users wanting deep understanding
- System administrators

**When to read**: When you need to understand how everything works together

---

### `STEP_BY_STEP_GUIDE.md`
**Location**: `/Patent_analyse/STEP_BY_STEP_GUIDE.md`

**Purpose**: Practical user guide with step-by-step instructions

**Contains**:
- First-time setup instructions
- Daily workflow procedures
- Common tasks with examples
- Advanced usage scenarios
- Troubleshooting solutions

**Who uses it**:
- End users performing analysis
- Operators running daily extractions
- Anyone following procedures

**When to read**: When performing specific tasks or solving problems

---

### `FILE_REFERENCE.md`
**Location**: `/Patent_analyse/FILE_REFERENCE.md`

**Purpose**: Complete reference of all files in the project (this document)

**Contains**:
- Description of every file
- File purposes and contents
- Relationships between files
- When files are created/modified

**Who uses it**:
- Developers understanding codebase
- Maintainers tracking file changes
- Anyone needing quick file reference

**When to read**: When you need to know what a specific file does

---

## 🦀 Rust Backend Files

### Source Code Files

#### `src/main.rs`
**Location**: `/rust_backend/src/main.rs`

**Purpose**: Entry point of Rust application

**Type**: Rust source code

**Key Contents**:
```rust
#[tokio::main]
async fn main() -> Result<()> {
    // 1. Load environment variables
    // 2. Connect to database
    // 3. Extract family IDs
    // 4. Write to CSV
}
```

**Functions**:
- Application initialization
- Orchestrates all components
- Error handling and logging
- CSV file writing

**Called by**: Cargo (when running `cargo run`)

**Calls**: 
- `db_connect::create_pool()`
- `get_family_ids::fetch_family_ids()`

**Produces**: `df_family_ids.csv`

**When modified**: 
- Changing application flow
- Adding new export formats
- Modifying error handling

---

#### `src/db_connect.rs`
**Location**: `/rust_backend/src/db_connect.rs`

**Purpose**: Database connection management

**Type**: Rust module

**Key Contents**:
```rust
pub async fn create_pool() -> Result<PgPool> {
    // Read DATABASE_URL from .env
    // Create connection pool
    // Return pool for queries
}
```

**Exports**:
- `create_pool()` function
- Connection pool type

**Used by**: `main.rs`, `get_family_ids.rs`

**Dependencies**: 
- sqlx (database driver)
- dotenv (environment variables)

**When modified**:
- Changing database type (PostgreSQL to MySQL)
- Adjusting connection pool settings
- Adding connection retry logic

---

#### `src/get_family_ids.rs`
**Location**: `/rust_backend/src/get_family_ids.rs`

**Purpose**: Core data extraction logic

**Type**: Rust module

**Key Contents**:
```rust
pub struct FamilyId {
    pub docdb_family_id: i64,
}

pub async fn fetch_family_ids(pool: &PgPool) -> Result<Vec<FamilyId>> {
    // Define SQL query
    // Execute query
    // Process results
    // Return data
}
```

**Exports**:
- `FamilyId` struct
- `fetch_family_ids()` function

**SQL Query**:
```sql
SELECT DISTINCT docdb_family_id
FROM tls201_appln
WHERE docdb_family_id IS NOT NULL
ORDER BY docdb_family_id
```

**Used by**: `main.rs`

**When modified**:
- Adding more data fields
- Changing query logic
- Adding filters (date, country, etc.)

---

#### `src/query.rs`
**Location**: `/rust_backend/src/query.rs`

**Purpose**: SQL query utilities and helpers

**Type**: Rust module

**Key Contents**:
```rust
// Query builders
pub fn build_query(filter: Option<&str>) -> String

// Query execution helpers
pub async fn execute_query<T>(pool: &PgPool, query: &str) -> Result<Vec<T>>
```

**Exports**:
- Query builder functions
- Generic query execution functions
- Result processing utilities

**Used by**: `get_family_ids.rs`, `main.rs`

**When modified**:
- Adding new query patterns
- Creating reusable query templates
- Implementing query optimization

---

### Configuration Files

#### `Cargo.toml`
**Location**: `/rust_backend/Cargo.toml`

**Purpose**: Rust project configuration and dependencies

**Type**: TOML configuration file

**Key Contents**:
```toml
[package]
name = "rust_backend"
version = "0.1.0"
edition = "2021"

[dependencies]
tokio = { version = "1.35", features = ["full"] }
sqlx = { version = "0.7", features = ["postgres"] }
csv = "1.3"
serde = "1.0"
dotenv = "0.15"

[profile.release]
opt-level = 3
lto = true
```

**Sections**:
- **[package]**: Project metadata
- **[dependencies]**: External libraries
- **[profile.release]**: Optimization settings

**When modified**:
- Adding new Rust dependencies
- Updating package versions
- Changing optimization levels

**Note**: After modifying, run `cargo update`

---

#### `Cargo.lock`
**Location**: `/rust_backend/Cargo.lock`

**Purpose**: Locked dependency versions

**Type**: Auto-generated TOML file

**Contains**: Exact versions of all dependencies and their dependencies

**When created**: First time running `cargo build`

**When modified**: 
- Running `cargo update`
- Adding new dependencies
- Automatically by Cargo

**Version control**: Should be committed to git (ensures reproducible builds)

**Manual editing**: ❌ Never edit manually

---

#### `.env`
**Location**: `/rust_backend/.env`

**Purpose**: Store database credentials and configuration

**Type**: Environment variable file

**Format**:
```env
DATABASE_URL=postgresql://user:password@host:port/database

# Or individual components
DB_HOST=localhost
DB_PORT=5432
DB_USER=patent_user
DB_PASSWORD=your_password
DB_NAME=patstat
```

**Security**: 
- ⚠️ **NEVER** commit to version control
- ✅ Add to `.gitignore`
- ✅ Use strong passwords
- ✅ Restrict file permissions

**When created**: During initial setup

**When modified**: 
- Changing database credentials
- Switching databases
- Updating connection strings

**Template**: Create `.env.example` with dummy values for others

---

#### `BACKEND_GUIDE.md`
**Location**: `/rust_backend/BACKEND_GUIDE.md`

**Purpose**: Detailed documentation for Rust backend

**Type**: Markdown documentation

**Contains**:
- Backend architecture
- File-by-file explanations
- Configuration options
- Performance tips
- Troubleshooting guide

**Who uses it**: Developers working on Rust backend

**When to read**: When modifying backend code or configuration

---

### Output Files

#### `df_family_ids.csv`
**Location**: `/rust_backend/df_family_ids.csv`

**Purpose**: Extracted patent family data (output from Rust)

**Type**: CSV data file

**Format**:
```csv
docdb_family_id
12345678
23456789
34567890
```

**Structure**:
- Header row with column names
- One record per row
- Plain text, comma-separated

**Created by**: Rust backend (`main.rs`)

**Used by**: Python frontend (all analysis tools)

**When created**: Every time `cargo run` executes successfully

**When modified**: Each new extraction (file is overwritten)

**Size**: Depends on data (typically 100KB - 100MB)

**Backup**: Consider versioning or timestamping important extractions

---

### Build Artifacts

#### `target/` Directory
**Location**: `/rust_backend/target/`

**Purpose**: Compiled binaries and build artifacts

**Type**: Directory with compiled code

**Structure**:
```
target/
├── debug/                  # Debug builds
│   ├── rust_backend.exe
│   ├── rust_backend.pdb    # Debug symbols
│   └── (dependencies)
│
└── release/                # Optimized builds
    ├── rust_backend.exe    # ⚡ Use this!
    └── (dependencies)
```

**Created by**: `cargo build` or `cargo run`

**Size**: Can be large (100MB - 1GB+)

**Cleaning**: Run `cargo clean` to remove

**Version control**: ❌ Never commit (add to `.gitignore`)

**Notes**:
- Debug build: Slower, more error information
- Release build: Fast, optimized for performance
- Always use `--release` for production

---

## 🐍 Python Frontend Files

### Source Code Modules

#### `src/__init__.py`
**Location**: `/python_frontend/src/__init__.py`

**Purpose**: Mark directory as Python package

**Type**: Python initialization file

**Contents**:
```python
"""
Patent Analysis Python Frontend
"""

from .data_loader import DataLoader
from .visualizer import PatentVisualizer

__version__ = "1.0.0"
__all__ = ['DataLoader', 'PatentVisualizer']
```

**Functions**:
- Makes `src/` importable as package
- Exports main classes
- Defines package version

**When modified**: When adding new modules to export

---

#### `src/data_loader.py`
**Location**: `/python_frontend/src/data_loader.py`

**Purpose**: Load and process CSV data

**Type**: Python module

**Size**: ~150 lines

**Main Class**: `DataLoader`

**Methods**:
- `__init__(data_path)` - Initialize loader
- `load_data()` - Read CSV into DataFrame
- `get_summary()` - Calculate statistics
- `export_to_excel(path)` - Export to Excel

**Dependencies**:
- pandas (data manipulation)
- pathlib (file paths)
- python-dotenv (environment variables)

**Used by**: `main.py`, `app.py`, custom scripts

**Input**: `df_family_ids.csv` from Rust backend

**Output**: pandas DataFrame

**When modified**:
- Adding data validation
- Implementing caching
- Adding new data processing methods

---

#### `src/visualizer.py`
**Location**: `/python_frontend/src/visualizer.py`

**Purpose**: Create visualizations from data

**Type**: Python module

**Size**: ~200 lines

**Main Class**: `PatentVisualizer`

**Methods**:
- `__init__(df)` - Initialize with DataFrame
- `plot_family_distribution()` - Histogram
- `plot_top_families(n)` - Bar chart
- `create_interactive_plot()` - Plotly chart
- `plot_summary_stats()` - 4-panel dashboard

**Dependencies**:
- matplotlib (static plots)
- seaborn (statistical plots)
- plotly (interactive charts)
- pandas (data processing)

**Used by**: `main.py`, `app.py`, custom scripts

**Input**: pandas DataFrame

**Output**: PNG images, HTML files

**When modified**:
- Adding new chart types
- Customizing plot styles
- Adding export options

---

### Application Files

#### `main.py`
**Location**: `/python_frontend/main.py`

**Purpose**: Command-line analysis script

**Type**: Python executable script

**Size**: ~80 lines

**What it does**:
1. Loads data from CSV
2. Prints summary statistics
3. Creates all visualizations
4. Exports to Excel
5. Prints completion message

**Run with**:
```bash
py main.py
./run_main.sh
run_main.bat
```

**Output**: All files in `output/` folder

**When to use**: Quick automated analysis

**When modified**:
- Changing default visualizations
- Adding command-line arguments
- Customizing output format

---

#### `app.py`
**Location**: `/python_frontend/app.py`

**Purpose**: Streamlit web dashboard

**Type**: Python Streamlit application

**Size**: ~400 lines

**Features**:
- Overview tab with metrics
- Visualizations tab with charts
- Data Explorer with search
- Export tab for downloads

**Run with**:
```bash
streamlit run app.py
./run_streamlit.sh
run_app.bat
```

**Access**: http://localhost:8501

**Port**: 8501 (default, configurable)

**When to use**: Interactive data exploration

**When modified**:
- Adding new tabs
- Customizing dashboard layout
- Adding new features

---

### Configuration Files

#### `requirements.txt`
**Location**: `/python_frontend/requirements.txt`

**Purpose**: Python package dependencies

**Type**: Text file with package specifications

**Format**:
```txt
pandas>=2.0.0
numpy>=1.24.0
matplotlib>=3.7.0
seaborn>=0.12.0
plotly>=5.14.0
streamlit>=1.28.0
python-dotenv>=1.0.0
openpyxl>=3.1.0
```

**Usage**:
```bash
pip install -r requirements.txt
```

**When modified**:
- Adding new Python packages
- Updating package versions
- Removing unused packages

**Note**: After adding packages manually, update file:
```bash
pip freeze > requirements.txt
```

---

#### `.env.example`
**Location**: `/python_frontend/.env.example`

**Purpose**: Template for environment configuration

**Type**: Example environment file

**Contents**:
```env
# Path to Rust backend data
RUST_DATA_PATH=../rust_backend/df_family_ids.csv

# Output directory
OUTPUT_DIR=./output
```

**Usage**: Copy to `.env` and customize

**When created**: During project setup

**Version control**: ✅ Commit this file (no secrets)

---

#### `.gitignore`
**Location**: `/python_frontend/.gitignore`

**Purpose**: Specify files to exclude from version control

**Type**: Git configuration file

**Key Entries**:
```gitignore
# Python
__pycache__/
*.pyc
venv/
.env

# Data and outputs
output/
*.csv
*.xlsx

# IDE
.vscode/
.idea/
```

**Why important**: Prevents committing sensitive or generated files

**When modified**: When adding new file types to ignore

---

### Helper Scripts

#### `run_app.bat`
**Location**: `/python_frontend/run_app.bat`

**Purpose**: Launch Streamlit dashboard (Windows)

**Type**: Windows batch file

**Contents**:
```batch
@echo off
venv\Scripts\streamlit.exe run app.py
pause
```

**Usage**: Double-click or run from CMD/PowerShell

**Platform**: Windows only

---

#### `run_main.bat`
**Location**: `/python_frontend/run_main.bat`

**Purpose**: Run analysis script (Windows)

**Type**: Windows batch file

**Contents**:
```batch
@echo off
venv\Scripts\python.exe main.py
pause
```

**Usage**: Double-click or run from CMD/PowerShell

**Platform**: Windows only

---

#### `run_streamlit.sh`
**Location**: `/python_frontend/run_streamlit.sh`

**Purpose**: Launch Streamlit dashboard (Git Bash/Linux)

**Type**: Shell script

**Contents**:
```bash
#!/bin/bash
./venv/Scripts/streamlit.exe run app.py
```

**Usage**: `./run_streamlit.sh`

**Platform**: Git Bash, Linux, macOS

**Permissions**: Must be executable (`chmod +x`)

---

#### `run_main.sh`
**Location**: `/python_frontend/run_main.sh`

**Purpose**: Run analysis script (Git Bash/Linux)

**Type**: Shell script

**Contents**:
```bash
#!/bin/bash
./venv/Scripts/python.exe main.py
```

**Usage**: `./run_main.sh`

**Platform**: Git Bash, Linux, macOS

---

#### `activate_env.bat`
**Location**: `/python_frontend/activate_env.bat`

**Purpose**: Activate virtual environment and open terminal

**Type**: Windows batch file

**Contents**:
```batch
@echo off
call venv\Scripts\activate.bat
cmd /k
```

**Usage**: Double-click to open terminal with venv activated

**Platform**: Windows only

---

### Documentation Files

#### `README.md`
**Location**: `/python_frontend/README.md`

**Purpose**: Python frontend overview

**Type**: Markdown documentation

**Contains**:
- Frontend features
- Installation instructions
- Usage examples
- Project structure

---

#### `FRONTEND_GUIDE.md`
**Location**: `/python_frontend/FRONTEND_GUIDE.md`

**Purpose**: Detailed Python frontend guide

**Type**: Markdown documentation

**Contains**:
- Architecture details
- Module descriptions
- Code examples
- Customization guide

---

#### `QUICKSTART.md`
**Location**: `/python_frontend/QUICKSTART.md`

**Purpose**: Quick reference guide

**Type**: Markdown documentation

**Contains**:
- Quick commands
- Common workflows
- Troubleshooting tips

---

#### `HOW_TO_RUN.md`
**Location**: `/python_frontend/HOW_TO_RUN.md`

**Purpose**: Detailed instructions for running scripts

**Type**: Markdown documentation

**Contains**:
- Multiple methods to run Python
- Platform-specific instructions
- Activation procedures

---

#### `GIT_BASH_GUIDE.md`
**Location**: `/python_frontend/GIT_BASH_GUIDE.md`

**Purpose**: Git Bash specific instructions

**Type**: Markdown documentation

**Contains**:
- Git Bash commands
- Unix-style path usage
- Activation methods

---

### Directories

#### `notebooks/`
**Location**: `/python_frontend/notebooks/`

**Purpose**: Jupyter notebooks for interactive analysis

**Contents**:
- `patent_analysis.ipynb` - Main analysis notebook

**Usage**: Optional, for exploratory analysis

**Created by**: User (optional component)

---

#### `output/`
**Location**: `/python_frontend/output/`

**Purpose**: Store generated visualizations and exports

**Contents**:
- `*.png` - Static chart images
- `*.html` - Interactive Plotly charts
- `*.xlsx` - Excel exports

**Created by**: `main.py`, `app.py`, visualizer methods

**Managed by**: Automatically created if doesn't exist

**Version control**: ❌ Don't commit (add to `.gitignore`)

---

#### `venv/`
**Location**: `/python_frontend/venv/`

**Purpose**: Python virtual environment

**Type**: Directory containing isolated Python installation

**Structure**:
```
venv/
├── Scripts/           # Executables (Windows)
│   ├── python.exe
│   ├── pip.exe
│   ├── streamlit.exe
│   └── activate.bat
├── Lib/              # Installed packages
│   └── site-packages/
└── pyvenv.cfg        # Configuration
```

**Created by**: `py -m venv venv`

**Size**: Can be large (200MB - 1GB+)

**Purpose**: Isolate project dependencies

**Version control**: ❌ Never commit

**Recreating**: Delete and run `py -m venv venv` again

---

## 📊 Generated/Output Files

### From Rust Backend

| File | Location | Type | Created By | Size | Purpose |
|------|----------|------|------------|------|---------|
| `df_family_ids.csv` | `rust_backend/` | CSV | `cargo run` | 100KB-100MB | Extracted patent data |
| `rust_backend.exe` | `rust_backend/target/release/` | Binary | `cargo build` | ~5MB | Compiled executable |

### From Python Frontend

| File | Location | Type | Created By | Size | Purpose |
|------|----------|------|------------|------|---------|
| `summary_stats.png` | `python_frontend/output/` | Image | `main.py` / visualizer | ~200KB | 4-panel overview |
| `family_distribution.png` | `python_frontend/output/` | Image | `main.py` / visualizer | ~80KB | Histogram |
| `top_20_families.png` | `python_frontend/output/` | Image | `main.py` / visualizer | ~180KB | Bar chart |
| `interactive_family_distribution.html` | `python_frontend/output/` | HTML | `main.py` / visualizer | ~5MB | Interactive chart |
| `family_ids_export.xlsx` | `python_frontend/output/` | Excel | `main.py` / data_loader | ~30KB | Excel export |

---

## 🔗 File Dependencies

### Rust Backend Flow
```
.env
  ↓ (read by)
db_connect.rs
  ↓ (creates pool for)
main.rs ← get_family_ids.rs ← query.rs
  ↓ (produces)
df_family_ids.csv
```

### Python Frontend Flow
```
df_family_ids.csv (from Rust)
  ↓ (read by)
data_loader.py
  ↓ (DataFrame passed to)
visualizer.py
  ↑ (used by)
main.py OR app.py
  ↓ (produces)
output/*.png
output/*.html
output/*.xlsx
```

---

## 📝 File Lifecycle

### Permanent Files (Version Control)
- All `.rs` source files
- `Cargo.toml`
- All `.py` source files
- `requirements.txt`
- All `.md` documentation
- `.gitignore`
- `.env.example`
- Helper scripts (`.bat`, `.sh`)

### Temporary Files (Excluded from Version Control)
- `.env` (contains secrets)
- `target/` (Rust build artifacts)
- `venv/` (Python virtual environment)
- `output/` (generated visualizations)
- `df_family_ids.csv` (extracted data)
- `__pycache__/` (Python bytecode)
- `Cargo.lock` (debatable - we include it)

### Auto-Generated Files
- `Cargo.lock` - By Cargo
- `df_family_ids.csv` - By Rust backend
- `output/*.png` - By Python visualizer
- `output/*.html` - By Python visualizer
- `output/*.xlsx` - By Python exporter

---

## ✅ File Checklist

### For New Users
- [ ] Read `README.md`
- [ ] Read `PROJECT_GUIDE.md`
- [ ] Follow `STEP_BY_STEP_GUIDE.md`
- [ ] Create `.env` in rust_backend
- [ ] Run `cargo build --release`
- [ ] Create `venv` in python_frontend
- [ ] Run `pip install -r requirements.txt`

### For Developers
- [ ] Read `BACKEND_GUIDE.md`
- [ ] Read `FRONTEND_GUIDE.md`
- [ ] Understand `src/main.rs`
- [ ] Understand `src/data_loader.py`
- [ ] Understand `src/visualizer.py`
- [ ] Review `app.py` structure

### For Daily Users
- [ ] Run `cargo run --release` (Rust)
- [ ] Check `df_family_ids.csv` created
- [ ] Run `py main.py` or `./run_streamlit.sh` (Python)
- [ ] View results in `output/` folder

---

## 🎯 Quick File Lookup

**Need to...**

| Task | File to Check |
|------|---------------|
| Change database credentials | `rust_backend/.env` |
| Modify SQL query | `rust_backend/src/get_family_ids.rs` |
| Add Rust dependency | `rust_backend/Cargo.toml` |
| Change data processing | `python_frontend/src/data_loader.py` |
| Add new visualization | `python_frontend/src/visualizer.py` |
| Add Python package | `python_frontend/requirements.txt` |
| Modify dashboard | `python_frontend/app.py` |
| Change quick analysis | `python_frontend/main.py` |
| Update documentation | Any `.md` file |
| Check outputs | `python_frontend/output/` |

---

**🎉 File Reference Complete!**

Every file in the Patent Analysis System is now documented. Use this as your quick reference guide!
