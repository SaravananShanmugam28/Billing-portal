import pandas as pd

def load_excel(file):
    """Load Excel file starting from Row 4, columns B to Z, ignoring empty rows/columns"""
    # Read from row 3 (0-indexed, so row 4 in Excel), columns B to Z
    df = pd.read_excel(file, sheet_name=0, header=3, usecols='B:Z')
    
    # Remove completely empty rows
    df = df.dropna(how='all')
    
    # Remove completely empty columns
    df = df.dropna(axis=1, how='all')
    
    # Reset index
    df = df.reset_index(drop=True)
    
    return df