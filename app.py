import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="Chennai Interior - Sales Portal",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
        .metric-card {
            background-color: #f0f2f6;
            padding: 20px;
            border-radius: 10px;
            margin: 10px 0;
        }
    </style>
""", unsafe_allow_html=True)

# Title
st.markdown("# 📊 Chennai Interior - Sales Report Portal")
st.markdown("---")

# Load data
@st.cache_data
def load_data():
    from excel_reader import load_excel
    file_path = Path("SalesReport/FY Apr 2025 to Mar 2026.xlsx")
    try:
        df = load_excel(str(file_path))
        return df
    except Exception as e:
        st.error(f"Error loading file: {e}")
        return None

# Load the data
df = load_data()

if df is not None:
    # Display data info in sidebar
    st.sidebar.markdown("## 📋 Data Overview")
    st.sidebar.write(f"**Total Records:** {len(df)}")
    st.sidebar.write(f"**Columns:** {len(df.columns)}")
    
    # Show column names
    st.sidebar.markdown("### Available Columns:")
    for col in df.columns:
        st.sidebar.write(f"• {col}")
    
    # Tabs for different views
    tab1, tab2, tab3, tab4, tab5 = st.tabs(["📈 Overview", "💰 Payment Received", "🔍 Data Analysis", "📊 Visualizations", "📥 Raw Data"])
    
    # TAB 1: Overview
    with tab1:
        from customer_analyzer import CustomerAnalyzer
        
        st.markdown("## Sales Summary")
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Records", len(df))
        with col2:
            st.metric("Total Columns", len(df.columns))
        with col3:
            # Try to get numeric columns for sum
            numeric_cols = df.select_dtypes(include=['number']).columns
            if len(numeric_cols) > 0:
                st.metric("Total Values", f"{df[numeric_cols[0]].sum():,.0f}")
        with col4:
            st.metric("Data Completeness", f"{(1 - df.isna().sum().sum() / (df.shape[0] * df.shape[1])) * 100:.1f}%")
        
        # Customer Analysis Section
        st.markdown("---")
        st.markdown("## 👥 Customer Summary")
        
        customer_analyzer = CustomerAnalyzer(df)
        customer_summary = customer_analyzer.get_customer_summary()
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Unique Customers", customer_summary['total_unique_customers'])
        with col2:
            st.metric("Repeat Customers", customer_summary['repeat_customers'])
        with col3:
            st.metric("One-time Customers", customer_summary['one_time_customers'])
        with col4:
            st.metric("Avg Transactions/Customer", f"{customer_summary['avg_transactions_per_customer']:.1f}")
        
        # Top customer
        if customer_summary['top_customer'] is not None:
            st.markdown("### Top Customer")
            col1, col2 = st.columns(2)
            with col1:
                st.info(f"**Customer:** {customer_summary['top_customer']['Customer']}")
            with col2:
                st.info(f"**Transactions:** {customer_summary['top_customer']['Frequency']}")
        
        # Customer visualizations
        st.markdown("### Customer Distribution")
        col1, col2 = st.columns(2)
        
        with col1:
            fig_bar = customer_analyzer.create_customer_chart()
            if fig_bar:
                st.plotly_chart(fig_bar, use_container_width=True)
        
        with col2:
            fig_pie = customer_analyzer.create_customer_pie()
            if fig_pie:
                st.plotly_chart(fig_pie, use_container_width=True)
        
        # Display first few rows
        st.markdown("---")
        st.markdown("### Data Preview")
        st.dataframe(df.head(10), use_container_width=True)
    
    # TAB 2: Payment Received
    with tab2:
        from payment_analyzer import PaymentAnalyzer
        
        st.markdown("## 💰 Payment Received Analysis")
        
        analyzer = PaymentAnalyzer(df)
        payment_summary = analyzer.get_payment_summary()
        
        # Display key metrics
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Payment Received", f"₹{payment_summary['total_payment_received']:,.2f}")
        with col2:
            st.metric("Payment Columns Found", payment_summary['number_of_payment_columns'])
        with col3:
            if payment_summary['breakdown']:
                avg_per_column = payment_summary['total_payment_received'] / len(payment_summary['breakdown'])
                st.metric("Average per Column", f"₹{avg_per_column:,.2f}")
        with col4:
            st.metric("Complete FY Period", "Apr 2025 - Mar 2026")
        
        # Display payment breakdown
        st.markdown("### Payment Breakdown by Column")
        if payment_summary['breakdown']:
            breakdown_df = pd.DataFrame({
                'Payment Category': list(payment_summary['breakdown'].keys()),
                'Amount Received': list(payment_summary['breakdown'].values())
            })
            breakdown_df = breakdown_df.sort_values('Amount Received', ascending=False)
            st.dataframe(breakdown_df, use_container_width=True)
        else:
            st.info("No payment columns identified. Check your data headers.")
        
        # Display visualizations
        col1, col2 = st.columns(2)
        
        with col1:
            fig_bar = analyzer.create_payment_chart()
            if fig_bar:
                st.plotly_chart(fig_bar, use_container_width=True)
        
        with col2:
            fig_pie = analyzer.create_pie_chart()
            if fig_pie:
                st.plotly_chart(fig_pie, use_container_width=True)
        
        # Summary details
        st.markdown("### Payment Columns Identified")
        if payment_summary['payment_columns_found']:
            for i, col in enumerate(payment_summary['payment_columns_found'], 1):
                st.write(f"{i}. {col}")
        else:
            st.warning("No payment-related columns found. Please check your data headers.")
    
    # TAB 3: Data Analysis
    with tab3:
        st.markdown("## Data Analysis")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("### Data Types")
            st.write(df.dtypes)
        
        with col2:
            st.markdown("### Missing Values")
            missing = df.isna().sum()
            if missing.sum() > 0:
                st.write(missing[missing > 0])
            else:
                st.success("✅ No missing values!")
        
        # Statistical summary
        st.markdown("### Statistical Summary")
        numeric_df = df.select_dtypes(include=['number'])
        if not numeric_df.empty:
            st.dataframe(numeric_df.describe(), use_container_width=True)
        else:
            st.info("No numeric columns found in the dataset.")
    
    # TAB 4: Visualizations
    with tab4:
        st.markdown("## Data Visualizations")
        
        numeric_cols = df.select_dtypes(include=['number']).columns.tolist()
        categorical_cols = df.select_dtypes(include=['object']).columns.tolist()
        
        if numeric_cols:
            st.markdown("### Numeric Data Visualization")
            selected_numeric = st.selectbox("Select a numeric column:", numeric_cols)
            
            col1, col2 = st.columns(2)
            with col1:
                fig_hist = px.histogram(df, x=selected_numeric, nbins=30, 
                                       title=f"Distribution of {selected_numeric}")
                st.plotly_chart(fig_hist, use_container_width=True)
            
            with col2:
                fig_box = px.box(df, y=selected_numeric,
                                title=f"Box Plot of {selected_numeric}")
                st.plotly_chart(fig_box, use_container_width=True)
        
        if categorical_cols:
            st.markdown("### Categorical Data Visualization")
            selected_categorical = st.selectbox("Select a categorical column:", categorical_cols)
            
            value_counts = df[selected_categorical].value_counts().head(10)
            fig_bar = px.bar(value_counts, 
                            title=f"Top 10 Values in {selected_categorical}",
                            labels={'value': 'Count', 'index': selected_categorical})
            st.plotly_chart(fig_bar, use_container_width=True)
    
    # TAB 5: Raw Data
    with tab5:
        st.markdown("## Complete Dataset")
        
        # Search functionality
        search_col = st.selectbox("Search in column:", df.columns)
        search_val = st.text_input(f"Search value in {search_col}:")
        
        if search_val:
            filtered_df = df[df[search_col].astype(str).str.contains(search_val, case=False, na=False)]
            st.write(f"Found {len(filtered_df)} matching records")
            st.dataframe(filtered_df, use_container_width=True)
        else:
            st.dataframe(df, use_container_width=True)
        
        # Download data
        csv = df.to_csv(index=False)
        st.download_button(
            label="📥 Download as CSV",
            data=csv,
            file_name="sales_report.csv",
            mime="text/csv"
        )
else:
    st.error("❌ Failed to load the Excel file. Please check the file path.")

# Footer
st.markdown("---")
st.markdown("*Built with Streamlit | Data Analysis Portal for Chennai Interior Sales*")
