import plotly.express as px
import plotly.graph_objects as go
import pandas as pd

class Visualizer:
    """Create interactive visualizations"""
    
    @staticmethod
    def create_histogram(df, column, title=None):
        """Create histogram for numeric data"""
        if title is None:
            title = f"Distribution of {column}"
        return px.histogram(df, x=column, nbins=30, title=title)
    
    @staticmethod
    def create_box_plot(df, column, title=None):
        """Create box plot for numeric data"""
        if title is None:
            title = f"Box Plot of {column}"
        return px.box(df, y=column, title=title)
    
    @staticmethod
    def create_bar_chart(df, column, top_n=10):
        """Create bar chart for categorical data"""
        value_counts = df[column].value_counts().head(top_n)
        return px.bar(value_counts, 
                     title=f"Top {top_n} Values in {column}",
                     labels={'value': 'Count', 'index': column})
    
    @staticmethod
    def create_scatter(df, x_col, y_col, color_col=None):
        """Create scatter plot"""
        return px.scatter(df, x=x_col, y=y_col, color=color_col,
                         title=f"{x_col} vs {y_col}")
    
    @staticmethod
    def create_pie_chart(df, column, top_n=10):
        """Create pie chart"""
        value_counts = df[column].value_counts().head(top_n)
        return px.pie(values=value_counts.values, names=value_counts.index,
                     title=f"Distribution of {column}")
