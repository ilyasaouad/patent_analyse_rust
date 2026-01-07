"""
Data Loader Module
Loads and processes data from Rust backend CSV files
"""

import pandas as pd
from pathlib import Path
from typing import Optional
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class DataLoader:
    """Load and process patent family data from Rust backend"""
    
    def __init__(self, data_path: Optional[str] = None):
        """
        Initialize DataLoader
        
        Args:
            data_path: Path to the CSV file. If None, uses env variable or default
        """
        if data_path is None:
            data_path = os.getenv('RUST_DATA_PATH', '../rust_backend/df_family_ids.csv')
        
        self.data_path = Path(data_path)
        self.df = None
    
    def load_data(self) -> pd.DataFrame:
        """
        Load data from CSV file
        
        Returns:
            DataFrame with patent family data
        """
        if not self.data_path.exists():
            raise FileNotFoundError(f"Data file not found: {self.data_path}")
        
        self.df = pd.read_csv(self.data_path)
        print(f"✓ Loaded {len(self.df)} records from {self.data_path.name}")
        return self.df
    
    def get_summary(self) -> dict:
        """
        Get summary statistics of the loaded data
        
        Returns:
            Dictionary with summary statistics
        """
        if self.df is None:
            raise ValueError("Data not loaded. Call load_data() first.")
        
        return {
            'total_records': len(self.df),
            'columns': list(self.df.columns),
            'unique_families': self.df['docdb_family_id'].nunique() if 'docdb_family_id' in self.df.columns else 0,
            'data_types': self.df.dtypes.to_dict(),
            'memory_usage': self.df.memory_usage(deep=True).sum() / 1024**2  # MB
        }
    
    def export_to_excel(self, output_path: str = 'output/family_ids.xlsx'):
        """
        Export data to Excel format
        
        Args:
            output_path: Path to save Excel file
        """
        if self.df is None:
            raise ValueError("Data not loaded. Call load_data() first.")
        
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        self.df.to_excel(output_path, index=False)
        print(f"✓ Exported to {output_path}")


if __name__ == "__main__":
    # Example usage
    loader = DataLoader()
    df = loader.load_data()
    
    print("\n=== Data Summary ===")
    summary = loader.get_summary()
    for key, value in summary.items():
        print(f"{key}: {value}")
    
    print("\n=== First 5 Records ===")
    print(df.head())
