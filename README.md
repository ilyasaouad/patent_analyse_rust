# Patent Analysis System

A hybrid Rust + Python system for patent family data extraction, analysis, and visualization.

## 🏗️ Architecture

```
┌─────────────────────┐
│   Rust Backend      │  ← Fast data extraction from database
│   (Data Extraction) │
└──────────┬──────────┘
           │
           │ df_family_ids.csv
           ↓
┌─────────────────────┐
│  Python Frontend    │  ← Analysis and visualization
│  (Analysis & Viz)   │
└─────────────────────┘
```

## 📁 Project Structure

```
Patent_analyse/
├── rust_backend/           # Rust application for data extraction
│   ├── src/
│   │   ├── main.rs              # Entry point
│   │   ├── db_connect.rs        # Database connection
│   │   ├── get_family_ids.rs    # Family ID extraction logic
│   │   └── query.rs             # Query utilities
│   ├── Cargo.toml               # Rust dependencies
│   ├── .env                     # Database credentials
│   └── df_family_ids.csv        # Output data
│
├── python_frontend/        # Python application for analysis
│   ├── src/
│   │   ├── data_loader.py       # Load data from Rust output
│   │   └── visualizer.py        # Create visualizations
│   ├── notebooks/
│   │   └── patent_analysis.ipynb # Interactive analysis
│   ├── output/                  # Generated plots and exports
│   ├── requirements.txt         # Python dependencies
│   ├── main.py                  # Quick-start script
│   └── README.md                # Python frontend docs
│
└── README.md                # This file
```

## 🚀 Quick Start

### 1. Rust Backend Setup

```bash
cd rust_backend

# Install dependencies and build
cargo build --release

# Run data extraction
cargo run --release
```

This will:
- Connect to the patent database
- Extract patent family IDs
- Save results to `df_family_ids.csv`

### 2. Python Frontend Setup

```bash
cd python_frontend

# Create virtual environment
python -m venv venv
.\venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac

# Install dependencies
pip install -r requirements.txt

# Run analysis
python main.py
```

This will:
- Load the CSV from Rust backend
- Generate visualizations
- Export results to Excel

## 🔄 Typical Workflow

1. **Extract Data** (Rust)
   ```bash
   cd rust_backend
   cargo run --release
   ```

2. **Analyze & Visualize** (Python)
   ```bash
   cd python_frontend
   python main.py
   ```

3. **Deep Dive** (Jupyter)
   ```bash
   cd python_frontend
   jupyter notebook notebooks/patent_analysis.ipynb
   ```

## 🎯 Why Rust + Python?

### Rust Backend Benefits
- ⚡ **Performance** - Fast database queries and data processing
- 🔒 **Safety** - Memory-safe operations
- 🎯 **Efficiency** - Minimal resource usage
- 📊 **Database** - Direct, efficient database connections

### Python Frontend Benefits
- 📊 **Rich Ecosystem** - pandas, matplotlib, plotly, seaborn
- 🧪 **Analysis Tools** - Statistical analysis, machine learning
- 📓 **Interactive** - Jupyter notebooks for exploration
- 🎨 **Visualization** - Beautiful, publication-ready plots

## 📦 Technologies Used

### Rust Backend
- **tokio** - Async runtime
- **sqlx** - Database connectivity
- **csv** - CSV file generation
- **dotenv** - Environment configuration

### Python Frontend
- **pandas** - Data manipulation
- **matplotlib** - Static plotting
- **plotly** - Interactive visualizations
- **seaborn** - Statistical plots
- **jupyter** - Interactive notebooks

## 📈 Current Features

- ✅ Extract patent family IDs from database (Rust)
- ✅ Load and process extracted data (Python)
- ✅ Generate summary statistics
- ✅ Create multiple visualization types
- ✅ Export results to Excel
- ✅ Interactive Jupyter notebook analysis

## 🔮 Future Enhancements

### Rust Backend
- [ ] Extract additional patent metadata
- [ ] Parallel processing for large datasets
- [ ] Incremental updates (only new data)
- [ ] Multiple output formats (JSON, Parquet)

### Python Frontend
- [ ] Temporal analysis (patent trends over time)
- [ ] Geographic analysis (by patent office)
- [ ] Technology classification analysis
- [ ] Machine learning models
- [ ] Web dashboard (Streamlit/Dash)
- [ ] Automated reporting (PDF generation)

### Integration
- [ ] Direct database access from Python
- [ ] Real-time pipeline (eliminate CSV intermediate)
- [ ] Automated workflow (scheduled runs)
- [ ] REST API for data access

## 🤝 Contributing

When adding features:

1. **Rust Backend** - For data extraction and processing
   - Add new extraction functions in `src/`
   - Update CSV output format if needed
   - Document in Rust README

2. **Python Frontend** - For analysis and visualization
   - Add new analysis methods in `src/`
   - Create corresponding visualizations
   - Update Jupyter notebook with examples

## 📝 Documentation

- **Rust Backend**: See `rust_backend/README.md` (if exists)
- **Python Frontend**: See `python_frontend/README.md`
- **Jupyter Notebook**: Interactive documentation in `python_frontend/notebooks/`

## 🐛 Troubleshooting

**Rust compilation errors:**
- Ensure Rust is installed: `rustc --version`
- Update Rust: `rustup update`

**Python import errors:**
- Activate virtual environment
- Reinstall dependencies: `pip install -r requirements.txt`

**CSV not found:**
- Run Rust backend first to generate data
- Check file path in Python scripts

## 📄 License

Patent analysis system for internal use.

---

**Built with ❤️ using Rust 🦀 and Python 🐍**
# patent_analyse_rust
