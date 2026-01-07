# Dynamic Patent Extraction - User Guide

## 🎯 Overview

Your Patent Analysis System now supports **dynamic data extraction** where users can specify:
- **Country** (e.g., NO, US, DE, EP)
- **Start Year** (e.g., 2020)
- **End Year** (e.g., 2023)

All directly from the Streamlit dashboard!

---

## 🆕 What's New?

### Rust Backend Enhancements
✅ **Command-line arguments** - Accept country and year parameters  
✅ **Flexible queries** - Filter data based on user input  
✅ **Help system** - Run `--help` to see options  

### Python Frontend Enhancements
✅ **Interactive controls** - Select country and years in dashboard  
✅ **One-click extraction** - Button to trigger Rust backend  
✅ **Progress indicators** - Shows extraction status  
✅ **Dynamic analysis** - Analyzes whatever data you extract  

---

## 🚀 Quick Start

### Option 1: Using New Dynamic Dashboard

```bash
cd ~/Desktop/Rust/Patent_analyse/python_frontend

# Git Bash
./run_dynamic_app.sh

# PowerShell/CMD
run_dynamic_app.bat

# Or directly
streamlit run app_dynamic.py
```

**Then in the browser:**
1. Select country from dropdown (e.g., NO, US, EP)
2. Set start year and end year
3. Click "🚀 Extract Data from Database"
4. Wait for extraction (5-30 seconds)
5. Explore analysis in tabs

---

### Option 2: Using Command Line (Rust Only)

```bash
cd ~/Desktop/Rust/Patent_analyse/rust_backend

# Example 1: Norway 2020-2023
cargo run --release -- --country NO --start-year 2020 --end-year 2023

# Example 2: United States 2021-2022
cargo run --release -- --country US --start-year 2021 --end-year 2022

# Example 3: European Patent Office 2019-2024
cargo run --release -- --country EP --start-year 2019 --end-year 2024

# See all options
cargo run --release -- --help
```

---

## 📖 How It Works

### Architecture Flow

```
User Interface (Streamlit)
    ↓
Selects: Country = "NO", Years = 2020-2023
    ↓
Clicks "Extract Data" button
    ↓
Python calls Rust backend:
    subprocess.run(["cargo", "run", "--release", "--",
                    "--country", "NO",
                    "--start-year", "2020",
                    "--end-year", "2023"])
    ↓
Rust Backend:
    1. Parses command-line arguments
    2. Connects to database
    3. Executes filtered SQL query:
       WHERE t206.person_ctry_code = 'NO'
       AND t201.appln_filing_year BETWEEN 2020 AND 2023
    4. Writes results to df_family_ids.csv
    ↓
Python Frontend:
    1. Detects CSV file created
    2. Loads data into DataFrame
    3. Generates analysis and visualizations
    4. Displays in dashboard
    ↓
User sees results and can export!
```

---

## 🎨 Dashboard Features

### Sidebar Controls

**Data Extraction Panel:**
- 🌍 **Country Dropdown** - 20+ countries pre-configured
- 📅 **Start Year** - Number input (1900-2025)
- 📅 **End Year** - Number input (1900-2025)
- 🚀 **Extract Button** - Trigger data extraction
- ✅ **Validation** - Ensures start ≤ end year

**Current Data Info:**
- Shows last extracted parameters
- Extraction timestamp
- Quick clear/reload option

### Main Dashboard Tabs

**1. Overview Tab** 📈
- Total records count
- Unique patent families
- Duplicate count
- Memory usage
- Statistics (mean, median, std dev)
- Top 5 families

**2. Visualizations Tab** 📊
- Family distribution histogram (adjustable bins)
- Top N families bar chart (adjustable N)
- Interactive Plotly charts
- ID range heatmap

**3. Data Explorer Tab** 🔍
- Search by family ID
- Filter for duplicates
- Sortable table
- Occurrence counts

**4. Export Tab** 📥
- Excel (.xlsx) format
- CSV (.csv) format
- JSON (.json) format
- Optional summary statistics

---

## 🛠️ Technical Details

### Rust Backend Changes

#### New Dependencies (Cargo.toml)
```toml
clap = { version = "4.5", features = ["derive"] }
```

#### Command-Line Arguments (main.rs)
```rust
#[derive(Parser, Debug)]
struct Args {
    #[arg(short, long, default_value = "NO")]
    country: String,

    #[arg(short, long, default_value_t = 2020)]
    start_year: i32,

    #[arg(short, long, default_value_t = 2023)]
    end_year: i32,

    #[arg(short, long, default_value = "df_family_ids.csv")]
    output: String,
}
```

#### SQL Query (get_family_ids.rs)
```sql
SELECT DISTINCT t201.docdb_family_id
FROM tls201_appln t201
INNER JOIN tls207_pers_appln t207
    ON t201.appln_id = t207.appln_id
INNER JOIN tls206_person t206
    ON t207.person_id = t206.person_id
WHERE t206.person_ctry_code = @P1      -- User's country
  AND t201.appln_filing_year BETWEEN @P2 AND @P3  -- User's years
ORDER BY t201.docdb_family_id
```

### Python Frontend Changes

#### Rust Execution Function
```python
def run_rust_extraction(country: str, start_year: int, end_year: int):
    """Call Rust backend with parameters"""
    
    # Use pre-compiled binary if available (fast)
    if binary_path.exists():
        cmd = [str(binary_path), 
               "--country", country,
               "--start-year", str(start_year),
               "--end-year", str(end_year)]
    else:
        # Use cargo run (slower but always works)
        cmd = ["cargo", "run", "--release", "--",
               "--country", country,
               "--start-year", str(start_year),
               "--end-year", str(end_year)]
    
    result = subprocess.run(cmd, cwd="rust_backend", 
                          capture_output=True, timeout=300)
    
    return success, message
```

---

## 📋 Available Countries

Pre-configured in dashboard:

| Code | Country |
|------|---------|
| NO | Norway |
| US | United States |
| EP | European Patent Office |
| DE | Germany |
| GB | United Kingdom |
| FR | France |
| JP | Japan |
| CN | China |
| KR | South Korea |
| CA | Canada |
| AU | Australia |
| SE | Sweden |
| DK | Denmark |
| FI | Finland |
| NL | Netherlands |
| CH | Switzerland |
| AT | Austria |
| BE | Belgium |
| ES | Spain |
| IT | Italy |

---

## ⚡ Performance Notes

### First Run
- **Time**: 1-2 minutes
- **Reason**: Rust compilation (one-time)
- **Tip**: Be patient!

### Subsequent Runs
- **Time**: 5-30 seconds (depends on data size)
- **Reason**: Binary is cached, only query runs
- **Tip**: Much faster!

### Large Date Ranges
- **Time**: May take longer (30s - 2min)
- **Reason**: More database records to fetch
- **Tip**: Start with smaller ranges for testing

---

## 🎯 Usage Examples

### Example 1: Norwegian Patents 2020
```
Dashboard Input:
  Country: NO - Norway
  Start Year: 2020
  End Year: 2020
  
Result: All Norwegian patent families from 2020
```

### Example 2: US Patents Last 5 Years
```
Dashboard Input:
  Country: US - United States
  Start Year: 2019
  End Year: 2023
  
Result: US patent families from 2019-2023
```

### Example 3: European Patents Recent
```
Dashboard Input:
  Country: EP - European Patent Office
  Start Year: 2022
  End Year: 2024
  
Result: EP patent families from 2022-2024
```

---

## 🐛 Troubleshooting

### Problem: "Rust backend not found"

**Solution 1: Build the Rust backend first**
```bash
cd ~/Desktop/Rust/Patent_analyse/rust_backend
cargo build --release
```

**Solution 2: Ensure cargo is in PATH**
```bash
# Check if cargo is available
cargo --version
```

---

### Problem: "Extraction timed out"

**Reason**: Query took longer than 5 minutes

**Solutions**:
1. Reduce date range (try 1-2 years)
2. Check database performance
3. Increase timeout in `app_dynamic.py` (line with `timeout=300`)

---

### Problem: "Database connection failed"

**Check**:
1. Is `.env` file configured correctly?
2. Is database server accessible?
3. Are credentials correct?

**Test connection manually**:
```bash
cd rust_backend
cargo run --release -- --country NO --start-year 2020 --end-year 2020
```

---

### Problem: "No data extracted"

**Possible reasons**:
1. No patents match criteria (try different country/years)
2. Database query returned empty result
3. CSV file not created

**Check**:
```bash
# See if CSV was created
ls rust_backend/df_family_ids.csv

# Check file size
ls -lh rust_backend/df_family_ids.csv
```

---

### Problem: Dashboard shows old data

**Solution 1: Click "Clear and Extract New Data" button**

**Solution 2: Refresh browser**
Press `F5` or click refresh

**Solution 3: Restart Streamlit**
```bash
# Stop with Ctrl+C
# Restart
streamlit run app_dynamic.py
```

---

## 🔧 Customization

### Add More Countries

**In `app_dynamic.py`, function `get_country_list()`:**
```python
def get_country_list():
    return {
        "NO": "Norway",
        "US": "United States",
        "IN": "India",        # ADD NEW
        "BR": "Brazil",       # ADD NEW
        # ... add more
    }
```

### Change Default Values

**In `app_dynamic.py`:**
```python
# Default country
selected_country = st.selectbox(
    "Country",
    country_options,
    index=0  # Change this to set different default
)

# Default years
start_year = st.number_input(
    "Start Year",
    value=2020,  # Change this
)
end_year = st.number_input(
    "End Year",
    value=2023,  # Change this
)
```

### Adjust Timeout

**In `app_dynamic.py`, function `run_rust_extraction()`:**
```python
result = subprocess.run(
    cmd,
    timeout=300  # Change to 600 for 10 minutes
)
```

---

## 📊 Comparison: Static vs Dynamic

### Original (Static) Workflow
```
1. Manually edit Rust source code
2. Change country/year hardcoded values
3. Run cargo build --release
4. Run extraction
5. Run Python analysis
```

**Pros**: Simple code  
**Cons**: Tedious for multiple queries

---

### New (Dynamic) Workflow
```
1. Open dashboard
2. Select parameters in UI
3. Click button
4. Done!
```

**Pros**: User-friendly, fast iterations  
**Cons**: Slightly more complex code

---

## 🎓 Advanced Usage

### Batch Processing Multiple Countries

**Create script: `batch_extract.py`**
```python
import subprocess
import time

countries = ["NO", "US", "DE", "FR"]
year_ranges = [(2020, 2021), (2021, 2022), (2022, 2023)]

for country in countries:
    for start, end in year_ranges:
        print(f"\nExtracting {country} {start}-{end}...")
        
        subprocess.run([
            "cargo", "run", "--release", "--",
            "--country", country,
            "--start-year", str(start),
            "--end-year", str(end),
            "--output", f"data_{country}_{start}_{end}.csv"
        ], cwd="../rust_backend")
        
        time.sleep(2)  # Brief pause between queries

print("Batch extraction complete!")
```

---

### Command-Line Interface (CLI)

You can also use Rust backend directly from command line:

```bash
# Show help
cargo run --release -- --help

# Custom output file
cargo run --release -- --country US --start-year 2020 --end-year 2023 --output us_2020_2023.csv

# Use short flags
cargo run --release -- -c NO -s 2020 -e 2023 -o norway.csv
```

---

## 📚 Files Modified

### Created
- ✅ `python_frontend/app_dynamic.py` - New dynamic dashboard
- ✅ `python_frontend/run_dynamic_app.bat` - Windows launcher
- ✅ `python_frontend/run_dynamic_app.sh` - Git Bash launcher
- ✅ `DYNAMIC_EXTRACTION_GUIDE.md` - This guide

### Modified
- ✅ `rust_backend/Cargo.toml` - Added clap dependency
- ✅ `rust_backend/src/main.rs` - Added argument parsing
- ✅ `rust_backend/src/get_family_ids.rs` - (Already had parameterized query!)

### Unchanged
- ✅ `python_frontend/app.py` - Original dashboard still works
- ✅ `python_frontend/main.py` - Quick analysis still works
- ✅ All documentation files

**Both dashboards work!** Choose based on your needs:
- **app.py**: Use pre-extracted data, faster to open
- **app_dynamic.py**: Extract data on-demand, more flexible

---

## ✅ Quick Command Reference

```bash
# Run dynamic dashboard
cd python_frontend
streamlit run app_dynamic.py

# Run Rust with custom parameters
cd rust_backend
cargo run --release -- --country NO --start-year 2020 --end-year 2023

# See Rust help
cargo run --release -- --help

# Test Rust without database (see argument parsing)
cargo run --release -- --help
```

---

## 🎉 Summary

You now have a fully integrated system where:

✅ Users select country and years in a web dashboard  
✅ Python automatically calls Rust backend  
✅ Rust extracts filtered data from database  
✅ Python loads and analyzes the results  
✅ Everything happens with one button click!

**No more manual code editing! No more terminal commands! Just click and analyze! 🚀**

---

**Questions or issues?** Refer to:
- `PROJECT_GUIDE.md` - Overall architecture
- `rust_backend/BACKEND_GUIDE.md` - Rust details
- `python_frontend/FRONTEND_GUIDE.md` - Python details
- `STEP_BY_STEP_GUIDE.md` - Basic usage

Happy analyzing! 📊
