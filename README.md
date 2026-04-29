# Supply Chain Analytics Dashboard

A professional, interactive supply chain forecasting dashboard built with Streamlit and Plotly. Analyze retail sales data, track demand trends, and make data-driven supply chain decisions.

## Features

✓ **Interactive Filters**
- Filter by Product Category (All or specific)
- Filter by Gender (All, Male, Female)
- Custom date range selection
- Real-time dashboard updates

✓ **Key Metrics**
- Total Sales
- Average Daily Sales
- Total Transactions
- Average Transaction Value

✓ **Interactive Charts**
- Sales by Product Category (hover-enabled bar chart)
- Weekly Sales Trend (smooth line chart with markers)
- Demand Forecast (actual vs 3-week moving average)
- Daily Sales Trend (detailed daily breakdown)

✓ **Data Export**
- Download filtered data as CSV
- Export for further analysis or sharing

✓ **Professional Design**
- Dark theme optimized for data visualization
- Consistent color palette (#4F8CFF, #2ECC71, #F1C40F)
- Clean, modern UI inspired by consulting dashboards

## Installation

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Setup

1. **Clone or download the project**
   ```bash
   cd "SC- Forecasting Project 1"
   ```

2. **Install dependencies**
   ```bash
   python -m pip install streamlit pandas plotly matplotlib
   ```

3. **Run the dashboard**
   ```bash
   python -m streamlit run app.py
   ```

4. **Access the dashboard**
   Open your browser to `http://localhost:8501`

## Project Structure

```
SC- Forecasting Project 1/
├── app.py                          # Main Streamlit application
├── README.md                        # This file
├── .streamlit/
│   └── config.toml                 # Streamlit configuration (dark theme)
├── data/
│   └── retail_sales_dataset.csv    # Sales data
├── notebooks/
│   └── analysis.ipynb              # Jupyter notebook for exploration
└── visuals/
    └── (output charts)
```

## Data Requirements

Your CSV file should contain the following columns:
- `Date` - Transaction date (YYYY-MM-DD format)
- `Product Category` - Product type/category
- `Gender` - Customer gender (Male/Female)
- `Total Amount` - Sale amount ($)

Example:
```
Date,Product Category,Gender,Total Amount
2024-01-01,Electronics,Male,250.50
2024-01-01,Clothing,Female,89.99
```

## How to Use

### 1. Load the Dashboard
- All data is displayed by default
- Dashboard automatically updates as you change filters

### 2. Apply Filters
- **Category Filter**: Select specific product category or "All"
- **Gender Filter**: Filter by Male, Female, or "All"
- **Date Range**: Pick start and end dates

### 3. View Metrics
- Top section shows 4 key KPIs
- Cards update based on selected filters

### 4. Analyze Charts
- **Hover** over data points for exact values
- **Zoom** by clicking and dragging on chart
- **Pan** by holding shift and dragging
- **Download** individual charts using the camera icon

### 5. Export Data
- Click "Download Filtered Data as CSV" button
- File downloads with applied filters

## Technologies Used

- **Streamlit** - Web app framework
- **Pandas** - Data manipulation and analysis
- **Plotly** - Interactive visualizations
- **Matplotlib** - Static charts (backup)
- **Python 3.12** - Programming language

## Configuration

The `.streamlit/config.toml` file contains theme settings:
```toml
[theme]
base="dark"
primaryColor="#4F8CFF"
backgroundColor="#0E1117"
secondaryBackgroundColor="#161B22"
textColor="#E6EDF3"
font="sans serif"
```

## Performance Tips

- For large datasets (>100K rows), filter by date range
- Use category filters to focus on specific products
- Export data for deeper analysis in Excel/Python

## Troubleshooting

### Charts not showing?
- Ensure data file path is correct: `data/retail_sales_dataset.csv`
- Check that CSV has required columns

### Slow performance?
- Narrow your date range
- Filter by specific category
- Reduce dataset size

### Streamlit not found?
```bash
python -m pip install streamlit --upgrade
```

## Future Enhancements

- [ ] Automated alerts (sales >30%, <20%)
- [ ] Predictive forecasting (ARIMA/Prophet)
- [ ] Seasonal decomposition
- [ ] Anomaly detection
- [ ] Multi-store comparison
- [ ] Custom KPI builder

## License

MIT License - feel free to use and modify

## Contact & Support

For questions or improvements, refer to Streamlit documentation:
- https://docs.streamlit.io
- https://plotly.com/python

---

**Built with** ❤️ **for Supply Chain Analytics by RM**
