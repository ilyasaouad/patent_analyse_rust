"""
Main entry point for Patent Analysis Python Frontend
Run this script for a quick analysis and visualization
"""

import sys
from pathlib import Path

# Add src to path
sys.path.append(str(Path(__file__).parent / 'src'))

from src.data_loader import DataLoader
from src.visualizer import PatentVisualizer


def main():
    """Main execution function"""
    print("=" * 60)
    print("Patent Family Analysis - Python Frontend")
    print("=" * 60)
    
    # Load data
    print("\n[1/3] Loading data from Rust backend...")
    loader = DataLoader(data_path='../rust_backend/df_family_ids.csv')
    df = loader.load_data()
    
    # Display summary
    print("\n[2/3] Generating summary statistics...")
    summary = loader.get_summary()
    print("\n=== Data Summary ===")
    for key, value in summary.items():
        if key != 'data_types':
            print(f"  {key}: {value}")
    
    # Create visualizations
    print("\n[3/3] Creating visualizations...")
    visualizer = PatentVisualizer(df)
    
    print("\n  → Creating summary statistics plot...")
    visualizer.plot_summary_stats(save=True)
    
    print("\n  → Creating family distribution plot...")
    visualizer.plot_family_distribution(save=True)
    
    print("\n  → Creating top families plot...")
    visualizer.plot_top_families(top_n=20, save=True)
    
    print("\n  → Creating interactive plot...")
    visualizer.create_interactive_plot(save=True)
    
    # Export results
    print("\n[Bonus] Exporting results to Excel...")
    loader.export_to_excel('output/family_ids_export.xlsx')
    
    print("\n" + "=" * 60)
    print("✓ Analysis complete!")
    print("=" * 60)
    print("\nGenerated files:")
    print("  - output/summary_stats.png")
    print("  - output/family_distribution.png")
    print("  - output/top_20_families.png")
    print("  - output/interactive_family_distribution.html")
    print("  - output/family_ids_export.xlsx")
    print("\nTip: Open the .html file in your browser for interactive visualization!")
    print("=" * 60)


if __name__ == "__main__":
    main()
