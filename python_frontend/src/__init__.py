"""
Patent Analysis Python Frontend
Integration with Rust backend for data extraction and Python for analysis/visualization
"""

from .data_loader import DataLoader
from .visualizer import PatentVisualizer

__version__ = "1.0.0"
__all__ = ['DataLoader', 'PatentVisualizer']
