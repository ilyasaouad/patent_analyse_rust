"""
Patent Family Analysis Dashboard - Dynamic with Rust Integration
Interactive web application with user-controlled data extraction
"""

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path
import sys
import subprocess
import time
from datetime import datetime

# Add src to path
sys.path.append(str(Path(__file__).parent / 'src'))

from src.data_loader import DataLoader
from src.visualizer import PatentVisualizer

# Page configuration
st.set_page_config(
    page_title="Patent Family Analysis - Dynamic",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .stButton>button {
        width: 100%;
        background-color: #1f77b4;
        color: white;
        font-weight: bold;
        padding: 0.5rem 1rem;
        border-radius: 0.5rem;
    }
    .stButton>button:hover {
        background-color: #145a8c;
    }
    .extraction-info {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
    }
</style>
""", unsafe_allow_html=True)

def run_rust_extraction(country: str, start_year: int, end_year: int) -> tuple[bool, str]:
    """
    Run Rust backend to extract data with user parameters
    
    Args:
        country: 2-letter country code
        start_year: Start year
        end_year: End year
        
    Returns:
        (success: bool, message: str)
    """
    try:
        # Path to Rust binary
        rust_backend = Path("../rust_backend")
        
        # Check if we have the release binary
        binary_path = rust_backend / "target/release/rust_backend.exe"
        
        if binary_path.exists():
            # Use pre-compiled binary (fast)
            cmd = [
                str(binary_path),
                "--country", country,
                "--start-year", str(start_year),
                "--end-year", str(end_year),
                "--output", "df_family_ids.csv"
            ]
            use_cargo = False
        else:
            # Use cargo run (slower, but works if not compiled)
            cmd = [
                "cargo", "run", "--release", "--",
                "--country", country,
                "--start-year", str(start_year),
                "--end-year", str(end_year),
                "--output", "df_family_ids.csv"
            ]
            use_cargo = True
        
        # Run the command
        result = subprocess.run(
            cmd,
            cwd=str(rust_backend),
            capture_output=True,
            text=True,
            timeout=300  # 5 minute timeout
        )
        
        if result.returncode == 0:
            # Parse output to get record count
            output_lines = result.stdout.split('\n')
            record_count = "unknown"
            for line in output_lines:
                if "Total unique families:" in line:
                    record_count = line.split(":")[-1].strip()
                    break
            
            return True, f"✓ Extraction successful! Found {record_count} patent families."
        else:
            error_msg = result.stderr if result.stderr else result.stdout
            return False, f"❌ Extraction failed: {error_msg}"
            
    except subprocess.TimeoutExpired:
        return False, "❌ Extraction timed out (>5 minutes). Try a smaller date range."
    except FileNotFoundError:
        return False, "❌ Rust backend not found. Please run 'cargo build --release' first."
    except Exception as e:
        return False, f"❌ Error: {str(e)}"

def get_country_list():
    """Return list of common country codes"""
    return {
        "NO": "Norway",
        "US": "United States",
        "EP": "European Patent Office",
        "DE": "Germany",
        "GB": "United Kingdom",
        "FR": "France",
        "JP": "Japan",
        "CN": "China",
        "KR": "South Korea",
        "CA": "Canada",
        "AU": "Australia",
        "SE": "Sweden",
        "DK": "Denmark",
        "FI": "Finland",
        "NL": "Netherlands",
        "CH": "Switzerland",
        "AT": "Austria",
        "BE": "Belgium",
        "ES": "Spain",
        "IT": "Italy",
    }

def main():
    # Header
    st.markdown('<div class="main-header">📊 Patent Family Analysis Dashboard</div>', unsafe_allow_html=True)
    st.markdown("### Dynamic Data Extraction with Rust Backend")
    st.markdown("---")
    
    # Initialize session state
    if 'data_extracted' not in st.session_state:
        st.session_state.data_extracted = False
    if 'df' not in st.session_state:
        st.session_state.df = None
    if 'last_params' not in st.session_state:
        st.session_state.last_params = None
    
    # Sidebar - Data Extraction Controls
    with st.sidebar:
        st.header("⚙️ Data Extraction")
        
        st.markdown("### Query Parameters")
        
        # Country selection
        country_map = get_country_list()
        country_options = [f"{code} - {name}" for code, name in country_map.items()]
        selected_country = st.selectbox(
            "Country",
            country_options,
            help="Select the country for patent family extraction"
        )
        country_code = selected_country.split(" - ")[0]
        
        # Year range
        col1, col2 = st.columns(2)
        with col1:
            start_year = st.number_input(
                "Start Year",
                min_value=1900,
                max_value=2025,
                value=2020,
                step=1
            )
        with col2:
            end_year = st.number_input(
                "End Year",
                min_value=1900,
                max_value=2025,
                value=2023,
                step=1
            )
        
        # Validation
        if start_year > end_year:
            st.error("⚠️ Start year must be <= End year")
            extract_disabled = True
        else:
            extract_disabled = False
        
        st.markdown("---")
        
        # Extract button
        if st.button("🚀 Extract Data from Database", disabled=extract_disabled, type="primary"):
            current_params = (country_code, start_year, end_year)
            
            with st.spinner(f"Extracting data for {country_code} ({start_year}-{end_year})..."):
                progress_text = st.empty()
                progress_text.text("Connecting to database...")
                
                success, message = run_rust_extraction(country_code, start_year, end_year)
                
                if success:
                    st.session_state.data_extracted = True
                    st.session_state.last_params = current_params
                    st.success(message)
                    progress_text.empty()
                    st.rerun()
                else:
                    st.error(message)
                    progress_text.empty()
        
        # Show current data info
        if st.session_state.data_extracted and st.session_state.last_params:
            st.markdown("---")
            st.markdown("### Current Data")
            country, s_year, e_year = st.session_state.last_params
            st.info(f"""
            **Country:** {country}  
            **Years:** {s_year} - {e_year}  
            **Status:** ✅ Loaded
            """)
            
            if st.button("🔄 Clear and Extract New Data"):
                st.session_state.data_extracted = False
                st.session_state.df = None
                st.session_state.last_params = None
                st.rerun()
        
        st.markdown("---")
        st.markdown("### 💡 Tips")
        st.markdown("""
        - **First time**: May take 1-2 min to compile Rust
        - **Subsequent runs**: Much faster (~5-30 sec)
        - **Large ranges**: May take longer
        - **No data?**: Try different parameters
        """)
    
    # Main content
    if not st.session_state.data_extracted:
        # Welcome screen
        st.info("👈 **Get Started:** Select parameters in the sidebar and click 'Extract Data'")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("### 🦀 Rust Backend")
            st.markdown("""
            - Fast database queries
            - Efficient data extraction
            - Direct SQL access
            """)
        
        with col2:
            st.markdown("### 🐍 Python Frontend")
            st.markdown("""
            - Interactive visualizations
            - Statistical analysis
            - Data exploration
            """)
        
        with col3:
            st.markdown("### 📊 Analysis Features")
            st.markdown("""
            - Overview metrics
            - Distribution charts
            - Top families
            - Data export
            """)
        
        st.markdown("---")
        st.markdown("### 📖 How to Use")
        st.markdown("""
        1. **Select Country**: Choose from dropdown (e.g., NO, US, EP)
        2. **Set Year Range**: Define start and end years
        3. **Extract Data**: Click button to run Rust backend
        4. **Analyze**: Explore results in dashboard tabs
        5. **Export**: Download results in various formats
        """)
        
    else:
        # Load and display data
        try:
            # Load data
            if st.session_state.df is None:
                loader = DataLoader(data_path='../rust_backend/df_family_ids.csv')
                df = loader.load_data()
                st.session_state.df = df
                summary = loader.get_summary()
            else:
                df = st.session_state.df
                loader = DataLoader(data_path='../rust_backend/df_family_ids.csv')
                summary = loader.get_summary()
            
            # Create tabs
            tabs = st.tabs(["📈 Overview", "📊 Visualizations", "🔍 Data Explorer", "📥 Export"])
            
            # TAB 1: Overview
            with tabs[0]:
                st.header("📈 Data Overview")
                
                # Key metrics
                col1, col2, col3, col4 = st.columns(4)
                
                with col1:
                    st.metric(
                        label="Total Records",
                        value=f"{summary['total_records']:,}"
                    )
                
                with col2:
                    st.metric(
                        label="Unique Families",
                        value=f"{summary['unique_families']:,}"
                    )
                
                with col3:
                    duplicate_count = summary['total_records'] - summary['unique_families']
                    st.metric(
                        label="Duplicates",
                        value=f"{duplicate_count:,}"
                    )
                
                with col4:
                    st.metric(
                        label="Memory Usage",
                        value=f"{summary['memory_usage']:.2f} MB"
                    )
                
                st.markdown("---")
                
                # Extraction info
                if st.session_state.last_params:
                    country, s_year, e_year = st.session_state.last_params
                    st.markdown(f"""
                    <div class="extraction-info">
                    <strong>📊 Current Dataset</strong><br>
                    <strong>Country:</strong> {country}<br>
                    <strong>Year Range:</strong> {s_year} - {e_year}<br>
                    <strong>Extracted:</strong> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
                    </div>
                    """, unsafe_allow_html=True)
                
                st.markdown("---")
                
                # Statistics
                col1, col2 = st.columns(2)
                
                with col1:
                    st.subheader("📊 Statistics")
                    family_counts = df['docdb_family_id'].value_counts()
                    
                    stats_df = pd.DataFrame({
                        'Metric': ['Mean', 'Median', 'Std Dev', 'Min', 'Max'],
                        'Value': [
                            f"{family_counts.mean():.2f}",
                            f"{family_counts.median():.0f}",
                            f"{family_counts.std():.2f}",
                            f"{family_counts.min():.0f}",
                            f"{family_counts.max():.0f}"
                        ]
                    })
                    st.dataframe(stats_df, use_container_width=True, hide_index=True)
                
                with col2:
                    st.subheader("🏆 Top 5 Patent Families")
                    top_5 = df['docdb_family_id'].value_counts().head(5).reset_index()
                    top_5.columns = ['Family ID', 'Count']
                    st.dataframe(top_5, use_container_width=True, hide_index=True)
            
            # TAB 2: Visualizations
            with tabs[1]:
                st.header("📊 Interactive Visualizations")
                
                # Visualization options
                viz_type = st.selectbox(
                    "Select Visualization",
                    ["Family Distribution", "Top Families", "Interactive Chart", "Heatmap"]
                )
                
                visualizer = PatentVisualizer(df)
                
                if viz_type == "Family Distribution":
                    st.subheader("Distribution of Patent Family Occurrences")
                    
                    col1, col2 = st.columns([3, 1])
                    
                    with col2:
                        bins = st.slider("Number of bins", 10, 100, 30)
                    
                    with col1:
                        family_counts = df['docdb_family_id'].value_counts()
                        
                        fig, ax = plt.subplots(figsize=(10, 6))
                        ax.hist(family_counts.values, bins=bins, color='steelblue', alpha=0.7, edgecolor='black')
                        ax.set_xlabel('Number of Occurrences', fontsize=12)
                        ax.set_ylabel('Number of Families', fontsize=12)
                        ax.set_title('Distribution of Patent Family Occurrences', fontsize=14, fontweight='bold')
                        ax.grid(axis='y', alpha=0.3)
                        
                        st.pyplot(fig)
                
                elif viz_type == "Top Families":
                    st.subheader("Top Patent Families by Occurrence")
                    
                    col1, col2 = st.columns([3, 1])
                    
                    with col2:
                        top_n = st.slider("Number of families", 5, 50, 20)
                    
                    with col1:
                        family_counts = df['docdb_family_id'].value_counts().head(top_n)
                        
                        fig, ax = plt.subplots(figsize=(10, max(8, top_n * 0.4)))
                        family_counts.plot(kind='barh', ax=ax, color='coral', edgecolor='black')
                        ax.set_xlabel('Count', fontsize=12)
                        ax.set_ylabel('Patent Family ID', fontsize=12)
                        ax.set_title(f'Top {top_n} Patent Families', fontsize=14, fontweight='bold')
                        ax.invert_yaxis()
                        
                        st.pyplot(fig)
                
                elif viz_type == "Interactive Chart":
                    st.subheader("Interactive Family Distribution (Plotly)")
                    
                    top_n = st.slider("Number of families to display", 10, 100, 30)
                    
                    family_counts = df['docdb_family_id'].value_counts().reset_index()
                    family_counts.columns = ['docdb_family_id', 'count']
                    
                    fig = px.bar(
                        family_counts.head(top_n),
                        x='docdb_family_id',
                        y='count',
                        title=f'Patent Family Distribution (Top {top_n})',
                        labels={'docdb_family_id': 'Family ID', 'count': 'Count'},
                        color='count',
                        color_continuous_scale='Blues'
                    )
                    
                    fig.update_layout(
                        xaxis_tickangle=-45,
                        height=600,
                        template='plotly_white'
                    )
                    
                    st.plotly_chart(fig, use_container_width=True)
                
                elif viz_type == "Heatmap":
                    st.subheader("Patent Family Occurrence Heatmap")
                    
                    # Create range-based heatmap
                    df['id_range'] = pd.cut(df['docdb_family_id'], bins=10)
                    range_counts = df['id_range'].value_counts().sort_index()
                    
                    fig, ax = plt.subplots(figsize=(12, 6))
                    sns.barplot(x=range_counts.index.astype(str), y=range_counts.values, ax=ax, palette='viridis')
                    ax.set_xlabel('Family ID Range', fontsize=12)
                    ax.set_ylabel('Count', fontsize=12)
                    ax.set_title('Patent Distribution by ID Range', fontsize=14, fontweight='bold')
                    plt.xticks(rotation=45, ha='right')
                    
                    st.pyplot(fig)
            
            # TAB 3: Data Explorer
            with tabs[2]:
                st.header("🔍 Data Explorer")
                
                # Search and filter
                col1, col2 = st.columns([2, 1])
                
                with col1:
                    search_term = st.text_input("🔎 Search Family ID", "")
                
                with col2:
                    show_duplicates = st.checkbox("Show only duplicates", False)
                
                # Filter data
                display_df = df.copy()
                
                if search_term:
                    display_df = display_df[display_df['docdb_family_id'].astype(str).str.contains(search_term)]
                
                if show_duplicates:
                    duplicate_ids = df['docdb_family_id'].value_counts()
                    duplicate_ids = duplicate_ids[duplicate_ids > 1].index
                    display_df = display_df[display_df['docdb_family_id'].isin(duplicate_ids)]
                
                # Display results
                st.subheader(f"📋 Results ({len(display_df):,} records)")
                
                # Add value counts column
                if len(display_df) > 0:
                    display_df['occurrence_count'] = display_df['docdb_family_id'].map(
                        df['docdb_family_id'].value_counts()
                    )
                
                st.dataframe(
                    display_df,
                    use_container_width=True,
                    height=400
                )
                
                # Quick stats on filtered data
                if len(display_df) > 0:
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("Filtered Records", f"{len(display_df):,}")
                    with col2:
                        st.metric("Unique Families", f"{display_df['docdb_family_id'].nunique():,}")
                    with col3:
                        if 'occurrence_count' in display_df.columns:
                            st.metric("Avg Occurrences", f"{display_df['occurrence_count'].mean():.2f}")
            
            # TAB 4: Export
            with tabs[3]:
                st.header("📥 Export Data")
                
                col1, col2 = st.columns(2)
                
                with col1:
                    st.subheader("Export Options")
                    
                    export_format = st.radio(
                        "Select format",
                        ["Excel (.xlsx)", "CSV (.csv)", "JSON (.json)"]
                    )
                    
                    include_summary = st.checkbox("Include summary statistics", True)
                    
                    if st.button("📥 Generate Export", type="primary"):
                        try:
                            output_dir = Path("output")
                            output_dir.mkdir(exist_ok=True)
                            
                            if export_format == "Excel (.xlsx)":
                                output_path = output_dir / "patent_export.xlsx"
                                
                                with pd.ExcelWriter(output_path) as writer:
                                    df.to_excel(writer, sheet_name='Raw Data', index=False)
                                    
                                    if include_summary:
                                        # Summary sheet
                                        family_summary = df['docdb_family_id'].value_counts().reset_index()
                                        family_summary.columns = ['Family ID', 'Count']
                                        family_summary.to_excel(writer, sheet_name='Summary', index=False)
                                
                                st.success(f"✅ Exported to {output_path}")
                            
                            elif export_format == "CSV (.csv)":
                                output_path = output_dir / "patent_export.csv"
                                df.to_csv(output_path, index=False)
                                st.success(f"✅ Exported to {output_path}")
                            
                            elif export_format == "JSON (.json)":
                                output_path = output_dir / "patent_export.json"
                                df.to_json(output_path, orient='records', indent=2)
                                st.success(f"✅ Exported to {output_path}")
                            
                        except Exception as e:
                            st.error(f"❌ Export failed: {str(e)}")
                
                with col2:
                    st.subheader("📊 Preview")
                    st.dataframe(df.head(10), use_container_width=True)
            
        except FileNotFoundError:
            st.error("❌ Data file not found. Please extract data first using the sidebar.")
        except Exception as e:
            st.error(f"❌ Error loading data: {str(e)}")
    
    # Footer
    st.markdown("---")
    st.markdown(
        """
        <div style='text-align: center; color: #666;'>
            <p>Patent Family Analysis Dashboard | Rust Backend + Python Frontend | Dynamic Data Extraction</p>
        </div>
        """,
        unsafe_allow_html=True
    )

if __name__ == "__main__":
    main()
