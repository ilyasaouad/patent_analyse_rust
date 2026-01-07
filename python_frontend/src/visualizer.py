"""
Visualizer Module
Create visualizations for patent family data
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path
from typing import Optional


class PatentVisualizer:
    """Create visualizations for patent family analysis"""
    
    def __init__(self, df: pd.DataFrame):
        """
        Initialize visualizer with data
        
        Args:
            df: DataFrame containing patent family data
        """
        self.df = df
        self.output_dir = Path('output')
        self.output_dir.mkdir(exist_ok=True)
        
        # Set style
        sns.set_style("whitegrid")
        plt.rcParams['figure.figsize'] = (12, 6)
    
    def plot_family_distribution(self, save: bool = True) -> None:
        """
        Plot distribution of patent families
        
        Args:
            save: Whether to save the plot to file
        """
        fig, ax = plt.subplots(figsize=(10, 6))
        
        # Count occurrences if there are duplicates
        if 'docdb_family_id' in self.df.columns:
            family_counts = self.df['docdb_family_id'].value_counts()
            
            ax.hist(family_counts.values, bins=30, color='steelblue', alpha=0.7, edgecolor='black')
            ax.set_xlabel('Number of Occurrences', fontsize=12)
            ax.set_ylabel('Number of Families', fontsize=12)
            ax.set_title('Distribution of Patent Family Occurrences', fontsize=14, fontweight='bold')
            ax.grid(axis='y', alpha=0.3)
            
            if save:
                output_path = self.output_dir / 'family_distribution.png'
                plt.savefig(output_path, dpi=300, bbox_inches='tight')
                print(f"✓ Saved: {output_path}")
            
            plt.show()
    
    def plot_top_families(self, top_n: int = 20, save: bool = True) -> None:
        """
        Plot top N patent families by count
        
        Args:
            top_n: Number of top families to display
            save: Whether to save the plot to file
        """
        if 'docdb_family_id' not in self.df.columns:
            print("Error: 'docdb_family_id' column not found")
            return
        
        family_counts = self.df['docdb_family_id'].value_counts().head(top_n)
        
        fig, ax = plt.subplots(figsize=(12, 8))
        family_counts.plot(kind='barh', ax=ax, color='coral', edgecolor='black')
        ax.set_xlabel('Count', fontsize=12)
        ax.set_ylabel('Patent Family ID', fontsize=12)
        ax.set_title(f'Top {top_n} Patent Families by Occurrence', fontsize=14, fontweight='bold')
        ax.invert_yaxis()
        
        if save:
            output_path = self.output_dir / f'top_{top_n}_families.png'
            plt.savefig(output_path, dpi=300, bbox_inches='tight')
            print(f"✓ Saved: {output_path}")
        
        plt.show()
    
    def create_interactive_plot(self, save: bool = True) -> go.Figure:
        """
        Create interactive Plotly visualization
        
        Args:
            save: Whether to save the plot to HTML file
            
        Returns:
            Plotly figure object
        """
        if 'docdb_family_id' not in self.df.columns:
            print("Error: 'docdb_family_id' column not found")
            return None
        
        family_counts = self.df['docdb_family_id'].value_counts().reset_index()
        family_counts.columns = ['docdb_family_id', 'count']
        
        fig = px.bar(
            family_counts.head(30),
            x='docdb_family_id',
            y='count',
            title='Patent Family Distribution (Top 30)',
            labels={'docdb_family_id': 'Family ID', 'count': 'Count'},
            color='count',
            color_continuous_scale='Blues'
        )
        
        fig.update_layout(
            xaxis_tickangle=-45,
            height=600,
            template='plotly_white'
        )
        
        if save:
            output_path = self.output_dir / 'interactive_family_distribution.html'
            fig.write_html(output_path)
            print(f"✓ Saved: {output_path}")
        
        return fig
    
    def plot_summary_stats(self, save: bool = True) -> None:
        """
        Plot summary statistics overview
        
        Args:
            save: Whether to save the plot to file
        """
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))
        fig.suptitle('Patent Family Data Overview', fontsize=16, fontweight='bold')
        
        # Total records
        axes[0, 0].text(0.5, 0.5, f"Total Records\n{len(self.df):,}", 
                       ha='center', va='center', fontsize=24, fontweight='bold')
        axes[0, 0].axis('off')
        
        # Unique families
        if 'docdb_family_id' in self.df.columns:
            unique_count = self.df['docdb_family_id'].nunique()
            axes[0, 1].text(0.5, 0.5, f"Unique Families\n{unique_count:,}", 
                           ha='center', va='center', fontsize=24, fontweight='bold', color='steelblue')
            axes[0, 1].axis('off')
            
            # Distribution plot
            family_counts = self.df['docdb_family_id'].value_counts()
            axes[1, 0].hist(family_counts.values, bins=20, color='coral', alpha=0.7, edgecolor='black')
            axes[1, 0].set_xlabel('Occurrences per Family')
            axes[1, 0].set_ylabel('Frequency')
            axes[1, 0].set_title('Family Occurrence Distribution')
            
            # Top 10 families
            top_10 = family_counts.head(10)
            axes[1, 1].barh(range(len(top_10)), top_10.values, color='lightgreen', edgecolor='black')
            axes[1, 1].set_yticks(range(len(top_10)))
            axes[1, 1].set_yticklabels([str(x)[:10] + '...' if len(str(x)) > 10 else str(x) for x in top_10.index])
            axes[1, 1].set_xlabel('Count')
            axes[1, 1].set_title('Top 10 Patent Families')
            axes[1, 1].invert_yaxis()
        
        plt.tight_layout()
        
        if save:
            output_path = self.output_dir / 'summary_stats.png'
            plt.savefig(output_path, dpi=300, bbox_inches='tight')
            print(f"✓ Saved: {output_path}")
        
        plt.show()


if __name__ == "__main__":
    # Example usage
    from data_loader import DataLoader
    
    loader = DataLoader()
    df = loader.load_data()
    
    visualizer = PatentVisualizer(df)
    visualizer.plot_summary_stats()
    visualizer.plot_family_distribution()
