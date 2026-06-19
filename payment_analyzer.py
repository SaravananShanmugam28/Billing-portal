import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

class PaymentAnalyzer:
    """Analyze and calculate payment received data"""
    
    def __init__(self, df):
        self.df = df
    
    def find_payment_columns(self):
        """Identify payment-related columns"""
        payment_keywords = ['payment', 'received', 'paid', 'amount', 'revenue', 'income']
        payment_cols = [col for col in self.df.columns 
                       if any(keyword.lower() in col.lower() for keyword in payment_keywords)]
        return payment_cols
    
    def calculate_total_payment(self):
        """Calculate total payment received for complete FY"""
        payment_cols = self.find_payment_columns()
        
        total = 0
        payment_breakdown = {}
        
        for col in payment_cols:
            try:
                # Try to convert to numeric
                numeric_series = pd.to_numeric(self.df[col], errors='coerce')
                col_sum = numeric_series.sum()
                if not pd.isna(col_sum) and col_sum != 0:
                    payment_breakdown[col] = col_sum
                    total += col_sum
            except:
                pass
        
        return {
            'total': total,
            'breakdown': payment_breakdown,
            'payment_columns': payment_cols
        }
    
    def get_payment_by_column(self):
        """Get payment breakdown by each column"""
        payment_cols = self.find_payment_columns()
        breakdown = {}
        
        for col in payment_cols:
            try:
                numeric_series = pd.to_numeric(self.df[col], errors='coerce')
                col_sum = numeric_series.sum()
                if not pd.isna(col_sum):
                    breakdown[col] = col_sum
            except:
                pass
        
        return breakdown
    
    def create_payment_chart(self):
        """Create visualization for payment received"""
        breakdown = self.get_payment_by_column()
        
        if breakdown:
            df_chart = pd.DataFrame({
                'Column': list(breakdown.keys()),
                'Amount': list(breakdown.values())
            })
            
            fig = px.bar(df_chart, x='Column', y='Amount',
                        title='Payment Received by Column',
                        labels={'Amount': 'Amount Received', 'Column': 'Payment Category'},
                        color='Amount',
                        color_continuous_scale='Viridis')
            return fig
        return None
    
    def get_payment_summary(self):
        """Get comprehensive payment summary"""
        result = self.calculate_total_payment()
        
        summary = {
            'total_payment_received': result['total'],
            'number_of_payment_columns': len(result['payment_columns']),
            'payment_columns_found': result['payment_columns'],
            'breakdown': result['breakdown']
        }
        
        return summary
    
    def create_pie_chart(self):
        """Create pie chart for payment distribution"""
        breakdown = self.get_payment_by_column()
        
        if breakdown:
            fig = px.pie(values=list(breakdown.values()),
                        names=list(breakdown.keys()),
                        title='Payment Distribution Across Columns')
            return fig
        return None
