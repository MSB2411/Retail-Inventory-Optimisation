# Retail Inventory Optimization using Big Data Analytics

A comprehensive project implementing inventory optimization using mathematical models (EOQ, ROP) and Big Data Analytics techniques.

## Project Overview

This project demonstrates:
- **Data Collection & Storage**: CSV/MySQL database integration
- **Data Analysis**: Pandas & NumPy for inventory analytics
- **Mathematical Optimization**: EOQ (Economic Order Quantity), ROP (Reorder Point) models
- **Visualization**: Interactive dashboards with Tableau/Power BI ready outputs
- **Big Data Processing**: Scalable inventory management system

## Tech Stack

### Data Collection & Storage
- **CSV/Excel**: Initial data handling
- **MySQL**: Structured relational database

### Data Analysis
- **Python**: Primary programming language
- **Pandas**: Data manipulation and analysis
- **NumPy**: Numerical computing

### Optimization & Modeling
- **SciPy**: Linear programming and optimization
- **Linear Programming**: Inventory level optimization
- **EOQ Model**: Economic Order Quantity calculation

### Visualization
- **Tableau/Power BI**: Business intelligence dashboards
- **Matplotlib/Seaborn**: Statistical visualizations
- **Plotly**: Interactive charts

### Development
- **Jupyter Notebook**: Interactive analysis and experimentation

## Project Structure

```
Retail_Inventory_Optimization/
├── data/                          # Data storage
│   ├── products.csv              # Product master data
│   ├── sales.csv                 # Sales transactions
│   └── inventory.csv             # Inventory records
├── src/                          # Source code modules
│   ├── data_generator.py         # Generate synthetic retail data
│   ├── optimization.py           # Mathematical optimization algorithms
│   └── database.py               # MySQL database operations
├── notebooks/                    # Jupyter notebooks
│   └── analysis.ipynb            # Complete analysis notebook
├── outputs/                      # Results and reports
├── requirements.txt              # Python dependencies
└── README.md                     # Project documentation
```

## Installation

1. **Clone/Setup the project**
```bash
cd Retail_Inventory_Optimization
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Generate sample data**
```bash
python src/data_generator.py
```

## Usage

### Step 1: Data Generation
```python
from src.data_generator import save_data
products_df, sales_df, inventory_df = save_data()
```

### Step 2: Run Optimization
```python
from src.optimization import run_optimization
optimizer = run_optimization(products_df, sales_df)
```

### Step 3: View Results
```python
eoq_df = optimizer.calculate_eoq()
rop_df = optimizer.calculate_reorder_point()
opt_df = optimizer.optimize_inventory_levels()
recommendations = optimizer.get_recommendations()
```

## Key Models

### 1. Economic Order Quantity (EOQ)
Calculates optimal order quantity to minimize total inventory cost:

**EOQ = √(2DS/H)**

Where:
- D = Annual demand
- S = Ordering cost per order
- H = Holding cost per unit per year

### 2. Reorder Point (ROP)
Determines when to reorder inventory:

**ROP = (Average Daily Demand × Lead Time) + Safety Stock**

### 3. Inventory Optimization
Uses linear programming to optimize inventory levels across all products considering:
- Budget constraints
- Demand variability
- Lead times
- Storage capacity

## Features

✓ Synthetic retail data generation (50 products, 365 days)
✓ EOQ calculation for each product
✓ Reorder Point analysis with safety stock
✓ Total cost optimization (ordering + holding costs)
✓ Actionable recommendations (Maintain/Reduce/Fast-Moving)
✓ MySQL database integration
✓ Interactive Jupyter notebooks
✓ Export results for BI visualization

## Data Files

### products.csv
- Product ID, Name, Category
- Unit Cost, Holding Cost, Order Cost
- Lead Time, Reorder Point, Safety Stock

### sales.csv
- Product ID, Date
- Quantity Sold, Price

### inventory.csv
- Product ID, Date
- Opening Stock, Inbound, Outbound, Closing Stock
- Warehouse ID

## Next Steps

1. Load notebooks: Open `notebooks/analysis.ipynb`
2. Explore data and optimization results
3. Connect to MySQL database for persistent storage
4. Create Tableau/Power BI dashboards
5. Export recommendations for business decision-making

## Author
B.Tech CSE Year 3, Semester 2
Big Data Analytics Project

## License
Educational Purpose - 2026
