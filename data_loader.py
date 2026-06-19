import pandas as pd
from pathlib import Path

class DataLoader:
    """Load and process Excel data"""
    
    def __init__(self, file_path):
        self.file_path = Path(file_path)
    
    def load_excel(self):
        """Load Excel file from Row 4, columns B to Z, ignoring empty rows/columns"""
        try:
            # Read from row 3 (0-indexed, so row 4 in Excel), columns B to Z
            df = pd.read_excel(self.file_path, sheet_name=0, header=3, usecols='B:Z')
            
            # Remove completely empty rows
            df = df.dropna(how='all')
            
            # Remove completely empty columns
            df = df.dropna(axis=1, how='all')
            
            # Reset index
            df = df.reset_index(drop=True)
            
            return df
        except FileNotFoundError:
            raise Exception(f"File not found: {self.file_path}")
        except Exception as e:
            raise Exception(f"Error loading file: {str(e)}")
    
    def get_summary(self, df):
        """Get data summary statistics"""
        return {
            'total_records': len(df),
            'total_columns': len(df.columns),
            'columns': df.columns.tolist(),
            'data_types': df.dtypes.to_dict(),
            'missing_values': df.isna().sum().to_dict(),
            'numeric_columns': df.select_dtypes(include=['number']).columns.tolist(),
            'categorical_columns': df.select_dtypes(include=['object']).columns.tolist(),
        }
    
    def get_payment_analysis(self, df):
        """Get payment analysis for complete FY"""
        from payment_analyzer import PaymentAnalyzer
        analyzer = PaymentAnalyzer(df)
        return analyzer.get_payment_summary()
    
    def get_customer_analysis(self, df):
        """Get customer analysis and categorization"""
        from customer_analyzer import CustomerAnalyzer
        analyzer = CustomerAnalyzer(df)
        return analyzer.get_customer_summary()
