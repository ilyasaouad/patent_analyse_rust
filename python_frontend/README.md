# Patent Analysis - Python Frontend

Python frontend for patent family data analysis and visualization, integrated with Rust backend for data extraction.

## 📁 Project Structure

```
Patent_analyse/
├── rust_backend/           # Rust application for data extraction
│   ├── src/
│   │   ├── main.rs
│   │   ├── db_connect.rs
│   │   ├── get_family_ids.rs
│   │   └── query.rs
│   ├── Cargo.toml
│   └── df_family_ids.csv  # Output from Rust backend
│
└── python_frontend/        # Python frontend (this project)
    ├── src/
    │   ├── __init__.py
    │   ├── data_loader.py    # Data loading utilities
    │   └── visualizer.py     # Visualization functions
    ├── notebooks/
    │   └── patent_analysis.ipynb  # Jupyter notebook for analysis
    ├── data/                 # Additional data files
    ├── output/               # Generated visualizations and exports
    ├── requirements.txt      # Python dependencies
    ├── main.py              # Quick-start script
    └── README.md            # This file
```

## 🚀 Getting Started

### Prerequisites

- Python 3.11 or higher
- Rust backend already configured and running
- pip (Python package installer)

### Installation

1. **Navigate to the python_frontend directory:**
   ```bash
   cd C:\Users\iao\Desktop\Rust\Patent_analyse\python_frontend
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python -m venv venv
   
   # Activate on Windows
   .\venv\Scripts\activate
   
   # Activate on Linux/Mac
   source venv/bin/activate
   ```

3. **Install required packages:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables (optional):**
   ```bash
   copy .env.example .env
   # Edit .env file if needed
   ```

## 📊 Usage

### Option 1: Quick Start (Command Line)

Run the main script for automatic analysis and visualization:

```bash
python main.py
```

This will:
- Load data from Rust backend
- Display summary statistics
- Generate all visualizations
- Export results to Excel

Output files will be saved in the `output/` directory.

### Option 2: Interactive Analysis (Jupyter Notebook)

For more detailed and interactive analysis:

1. **Start Jupyter Notebook:**
   ```bash
   jupyter notebook
   ```

2. **Open the notebook:**
   - Navigate to `notebooks/patent_analysis.ipynb`
   - Run cells step by step for interactive analysis

### Option 3: Python Scripts

Use the modules directly in your own scripts:

```python
from src.data_loader import DataLoader
from src.visualizer import PatentVisualizer

# Load data
loader = DataLoader(data_path='../rust_backend/df_family_ids.csv')
df = loader.load_data()

# Get summary
summary = loader.get_summary()
print(summary)

# Create visualizations
visualizer = PatentVisualizer(df)
visualizer.plot_summary_stats()
visualizer.plot_family_distribution()
visualizer.plot_top_families(top_n=20)

# Interactive plot
fig = visualizer.create_interactive_plot()
fig.show()

# Export to Excel
loader.export_to_excel('output/my_export.xlsx')
```

## 📈 Available Visualizations

1. **Summary Statistics** - Overview dashboard with key metrics
2. **Family Distribution** - Histogram of patent family occurrences
3. **Top Families** - Bar chart of most common patent families
4. **Interactive Plot** - Plotly interactive visualization (HTML)

All plots are automatically saved to the `output/` directory.

## 🔧 Workflow

### Full Analysis Pipeline

1. **Extract Data (Rust Backend)**
   ```bash
   cd ../rust_backend
   cargo run --release
   ```
   This generates `df_family_ids.csv`

2. **Analyze Data (Python Frontend)**
   ```bash
   cd ../python_frontend
   python main.py
   ```
   This loads the CSV and creates visualizations

3. **Deep Dive (Jupyter)**
   ```bash
   jupyter notebook notebooks/patent_analysis.ipynb
   ```
   For custom analysis and exploration

## 📦 Dependencies

Main packages used:
- **pandas** - Data manipulation and analysis
- **numpy** - Numerical computing
- **matplotlib** - Static plotting
- **seaborn** - Statistical visualization
- **plotly** - Interactive visualizations
- **jupyter** - Interactive notebooks

See `requirements.txt` for complete list.

## 🎯 Features

- ✅ Load CSV data from Rust backend
- ✅ Comprehensive data summary statistics
- ✅ Multiple visualization types (static and interactive)
- ✅ Export results to Excel
- ✅ Jupyter notebook for interactive analysis
- ✅ Modular code structure for easy extension
- ✅ Type hints for better code clarity

## 🔮 Future Enhancements

Potential features to add:

1. **Advanced Analytics**
   - Temporal analysis (if dates are added to Rust extraction)
   - Geographic analysis (patent office jurisdictions)
   - Technology classification analysis

2. **Machine Learning**
   - Clustering patent families
   - Anomaly detection
   - Predictive modeling

3. **Dashboard**
   - Web-based dashboard using Streamlit or Dash
   - Real-time updates when Rust backend runs
   - User-friendly filters and controls

4. **Database Integration**
   - Direct database queries from Python
   - Eliminate CSV intermediate step
   - Real-time data updates

5. **Reporting**
   - Automated PDF report generation
   - Email notifications
   - Scheduled analysis runs

## 🤝 Integration with Rust Backend

The Python frontend reads the CSV file generated by the Rust backend:

```
Rust Backend (Data Extraction) → CSV File → Python Frontend (Analysis & Viz)
```

To modify what data is extracted, update the Rust backend code. The Python frontend will automatically adapt to new columns in the CSV.

## 📝 Notes

- Ensure the Rust backend has run and generated `df_family_ids.csv` before running Python analysis
- The `output/` directory is created automatically if it doesn't exist
- All visualizations are saved with high DPI (300) for publication quality

## 🐛 Troubleshooting

**Issue: FileNotFoundError**
- Make sure the Rust backend has run and created `df_family_ids.csv`
- Check the path in `.env` or when initializing `DataLoader`

**Issue: Module not found**
- Ensure you've activated the virtual environment
- Run `pip install -r requirements.txt` again

**Issue: Visualization not showing**
- For notebooks: Make sure `%matplotlib inline` is run
- For scripts: Plots are saved to `output/` directory

## 📄 License

Part of the Patent Analysis project.

## 👤 Author

Created for patent family analysis workflow.

---

**Happy Analyzing! 📊🚀**
