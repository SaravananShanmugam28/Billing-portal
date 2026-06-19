import pandas as pd
import plotly.express as px

class CustomerAnalyzer:
    """Analyze and categorize customer data"""
    
    def __init__(self, df):
        self.df = df
    
    def find_customer_columns(self):
        """Identify customer-related columns"""
        customer_keywords = ['customer', 'client', 'name', 'party', 'buyer', 'account']
        customer_cols = [col for col in self.df.columns 
                        if any(keyword.lower() in col.lower() for keyword in customer_keywords)]
        return customer_cols
    
    def count_unique_customers(self):
        """Count unique individual customers"""
        customer_cols = self.find_customer_columns()
        
        if not customer_cols:
            return {'total_unique': 0, 'by_column': {}}
        
        total_unique = set()
        by_column = {}
        
        for col in customer_cols:
            try:
                # Get unique values, excluding NaN
                unique_vals = self.df[col].dropna().unique()
                by_column[col] = len(unique_vals)
                total_unique.update(unique_vals)
            except:
                pass
        
        return {
            'total_unique': len(total_unique),
            'by_column': by_column,
            'customer_columns': customer_cols
        }
    
    def get_customer_frequency(self):
        """Get frequency of each customer"""
        customer_cols = self.find_customer_columns()
        
        if not customer_cols:
            return pd.DataFrame()
        
        all_customers = []
        for col in customer_cols:
            customers = self.df[col].dropna().tolist()
            all_customers.extend(customers)
        
        frequency_df = pd.DataFrame({
            'Customer': all_customers
        }).value_counts().reset_index()
        frequency_df.columns = ['Customer', 'Frequency']
        
        return frequency_df.sort_values('Frequency', ascending=False)
    
    def create_customer_chart(self):
        """Create bar chart for top customers"""
        freq_df = self.get_customer_frequency()
        
        if freq_df.empty:
            return None
        
        top_n = min(15, len(freq_df))
        top_customers = freq_df.head(top_n)
        
        fig = px.bar(top_customers, x='Customer', y='Frequency',
                    title=f'Top {top_n} Customers by Transaction Frequency',
                    labels={'Frequency': 'Number of Transactions', 'Customer': 'Customer Name'},
                    color='Frequency',
                    color_continuous_scale='Viridis')
        fig.update_layout(xaxis_tickangle=-45)
        return fig
    
    def create_customer_pie(self):
        """Create pie chart for customer distribution"""
        freq_df = self.get_customer_frequency()
        
        if freq_df.empty:
            return None
        
        top_n = min(10, len(freq_df))
        top_customers = freq_df.head(top_n)
        others = len(freq_df) - top_n
        
        if others > 0:
            other_freq = freq_df.iloc[top_n:]['Frequency'].sum()
            top_customers = pd.concat([
                top_customers,
                pd.DataFrame({'Customer': ['Others'], 'Frequency': [other_freq]})
            ])
        
        fig = px.pie(top_customers, values='Frequency', names='Customer',
                    title='Customer Distribution by Transaction Count')
        return fig
    
    def get_customer_summary(self):
        """Get comprehensive customer summary"""
        counts = self.count_unique_customers()
        freq_df = self.get_customer_frequency()
        
        summary = {
            'total_unique_customers': counts['total_unique'],
            'customer_columns_found': counts['customer_columns'],
            'by_column': counts['by_column'],
            'repeat_customers': len(freq_df[freq_df['Frequency'] > 1]) if not freq_df.empty else 0,
            'one_time_customers': len(freq_df[freq_df['Frequency'] == 1]) if not freq_df.empty else 0,
            'avg_transactions_per_customer': freq_df['Frequency'].mean() if not freq_df.empty else 0,
            'top_customer': freq_df.iloc[0] if not freq_df.empty else None
        }
        
        return summary
