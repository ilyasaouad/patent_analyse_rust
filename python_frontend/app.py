"""
Patent Family Analysis Dashboard
Streamlit web application for interactive patent data visualization
"""

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path
import sys

# Add src to path
sys.path.append(str(Path(__file__).parent / 'src'))

from src.data_loader import DataLoader
from src.visualizer import PatentVisualizer

# Page configuration
st.set_page_config(
    page_title="Patent Family Analysis",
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
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
</style>
""", unsafe_allow_html=True)

# Cache data loading
@st.cache_data
def load_patent_data(data_path):
    """Load patent data with caching"""
    loader = DataLoader(data_path=data_path)
    df = loader.load_data()
    summary = loader.get_summary()
    return df, summary, loader

def main():
    # Header
    st.markdown('<div class="main-header">📊 Patent Family Analysis Dashboard</div>', unsafe_allow_html=True)
    st.markdown("---")
    
    # Sidebar
    with st.sidebar:
        st.header("⚙️ Configuration")
        
        # Data source selection
        data_path = st.text_input(
            "Data Path",
            value="../rust_backend/df_family_ids.csv",
            help="Path to the CSV file from Rust backend"
        )
        
        st.markdown("---")
        
        # Refresh data button
        if st.button("🔄 Refresh Data"):
            st.cache_data.clear()
            st.rerun()
        
        st.markdown("---")
        st.info("💡 **Tip**: Update the data path if your CSV is in a different location.")
    
    # Load data
    try:
        with st.spinner("Loading data from Rust backend..."):
            df, summary, loader = load_patent_data(data_path)
        
        st.success(f"✅ Loaded {len(df):,} records successfully!")
        
    except FileNotFoundError:
        st.error(f"❌ File not found: {data_path}")
        st.info("Make sure the Rust backend has run and generated the CSV file.")
        return
    except Exception as e:
        st.error(f"❌ Error loading data: {str(e)}")
        return
    
    # Main content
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
    
    # Footer
    st.markdown("---")
    st.markdown(
        """
        <div style='text-align: center; color: #666;'>
            <p>Patent Family Analysis Dashboard | Powered by Rust Backend + Python Frontend</p>
        </div>
        """,
        unsafe_allow_html=True
    )

if __name__ == "__main__":
    main()
