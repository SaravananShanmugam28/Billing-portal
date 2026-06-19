# Chennai Interior - Sales Report Portal

A flexible and scalable Streamlit + Python Portal for analyzing and visualizing sales data.

## 📋 Project Structure

```
Chennai Interior/
├── app.py                    # Main Streamlit application
├── data_loader.py            # Data loading utilities
├── payment_analyzer.py       # Payment received analysis
├── customer_analyzer.py      # Customer categorization analysis
├── visualizer.py             # Visualization utilities
├── excel_reader.py           # Excel reading functions
├── requirments.txt          # Python dependencies
└── SalesReport/
    └── FY Apr 2025 to Mar 2026.xlsx  # Sales data
```

## 🚀 Installation & Setup

### 1. Activate Virtual Environment
```bash
# Windows Command Prompt
venv\Scripts\activate

# Windows PowerShell
venv\Scripts\Activate.ps1
```

### 2. Install Dependencies
```bash
pip install -r requirments.txt
```

### 3. Run the Streamlit Portal
```bash
streamlit run app.py
```

The portal will open in your default browser at `http://localhost:8501`

## 📊 Features

### 🎯 Dashboard Overview
- Total records and columns summary
- Data completeness percentage
- Preview of first 10 rows
### 👥 Customer Analysis Summary (NEW!)
- **Total Unique Customers** - Count of individual customers
- **Repeat Customers** - Customers with multiple transactions
- **One-time Customers** - Customers with single transaction
- **Average Transactions per Customer** - Customer engagement metric
- **Top Customer** - Highest transaction customer
- **Customer Distribution Charts** - Bar & pie visualizations
- **Customer Frequency Ranking** - Top 15 customers
### � Payment Received Analysis
- **Total Payment Received** for complete FY (Apr 2025 - Mar 2026)
- **Payment breakdown** by column
- **Average payment** per column
- **Visual representations**: Bar chart & Pie chart
- **Payment columns identified** in the dataset

### �🔍 Data Analysis
- Data type detection
- Missing values identification
- Statistical summaries
- Descriptive statistics

### 📈 Interactive Visualizations
- **Histograms**: Distribution analysis
- **Box Plots**: Outlier detection
- **Bar Charts**: Top values ranking
- **Pie Charts**: Categorical distribution
- **Scatter Plots**: Relationship analysis

### 📥 Data Exploration
- Full dataset browsing
- Search functionality
- CSV export capability

## 📦 Dependencies

- `streamlit` - Web application framework
- `pandas` - Data manipulation and analysis
- `plotly` - Interactive visualizations
- `openpyxl` - Excel file support
- `sqlalchemy` - Database operations (optional)

## 🎨 Customization

### Modify Data Source
Edit `app.py` line to change the Excel file path:
```python
file_path = Path("SalesReport/FY Apr 2025 to Mar 2026.xlsx")
```

### Add Custom Visualizations
Extend the `Visualizer` class in `visualizer.py` with custom charts.

### Customize Styling
Modify the CSS in `app.py` under `st.markdown()` for custom themes.

## 💡 Usage Examples

1. **Overview Tab**: Get quick insights on data size, completeness, and customer summary
2. **Payment Received Tab**: View total FY payment received and breakdown by category
3. **Data Analysis Tab**: Understand data types and statistical properties
4. **Visualizations Tab**: Explore patterns and distributions
5. **Raw Data Tab**: Search and download filtered data

## 🔧 Troubleshooting

### Port Already in Use
```bash
streamlit run app.py --server.port 8502
```

### Memory Issues with Large Files
```bash
streamlit run app.py --logger.level=error
```

### Cache Issues
```bash
streamlit cache clear
```

## 📝 Notes

- The portal uses caching for fast data loading
- All visualizations are interactive (zoom, pan, hover info)
- CSV export includes all filtered data
- Sidebar provides quick data overview

## 🎓 Future Enhancements

- Database integration for real-time data
- Advanced filtering and aggregation
- Custom report generation
- Data validation and quality checks
- User authentication
- Export to PDF/Excel reports

---

**Built with ❤️ using Streamlit | Chennai Interior Sales Analysis Portal**
