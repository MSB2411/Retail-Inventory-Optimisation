## Quick Start Guide

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Generate Sample Data
```bash
python src/data_generator.py
```
This creates:
- `data/products.csv` (50 products)
- `data/sales.csv` (365 days of sales data)
- `data/inventory.csv` (inventory movements)

### 3. Run the Analysis Notebook
Open `notebooks/analysis.ipynb` in Jupyter and run all cells to:
- ✓ Load and explore data
- ✓ Calculate EOQ for each product
- ✓ Determine reorder points
- ✓ Optimize inventory levels
- ✓ Generate visualizations
- ✓ Export results

### 4. View Results
Check the `outputs/` directory for:
- **CSV Files**: For Tableau/Power BI import
  - `eoq_results.csv`
  - `rop_results.csv`
  - `optimization_results.csv`
  - `recommendations.csv`
  - `combined_results.csv`

- **Visualizations** (PNG):
  - `demand_analysis.png`
  - `eoq_analysis.png`
  - `rop_analysis.png`
  - `optimization_analysis.png`
  - `recommendations.png`

### 5. (Optional) Connect to MySQL
Uncomment and run in notebook:
```python
from src.database import InventoryDatabase

db = InventoryDatabase(host='localhost', user='root', password='your_password')
db.connect()
db.create_tables()
db.insert_products(products_df)
db.insert_optimization_results(opt_df)
```

---

## Project Structure

```
Retail_Inventory_Optimization/
├── data/                    # Generated/imported data (CSV)
├── src/                     # Core modules
│   ├── data_generator.py   # Generate synthetic data
│   ├── optimization.py     # EOQ, ROP, optimization algorithms
│   └── database.py         # MySQL integration
├── notebooks/
│   └── analysis.ipynb      # Complete analysis workflow
├── outputs/                # Results, exports, visualizations
├── requirements.txt        # Dependencies
└── README.md              # Full documentation
```

---

## Key Formulas Used

### 1. Economic Order Quantity (EOQ)
```
EOQ = √(2DS/H)

Where:
  D = Annual demand
  S = Ordering cost per order
  H = Holding cost per unit per year
```

### 2. Reorder Point (ROP)
```
ROP = (Average Daily Demand × Lead Time) + Safety Stock

Where:
  Lead Time = Supplier lead time in days
  Safety Stock = Buffer inventory
```

### 3. Total Inventory Cost
```
Total Cost = (D/EOQ × S) + (EOQ/2 × H)

Where:
  First term = Annual ordering cost
  Second term = Annual carrying cost
```

---

## What Each Module Does

### data_generator.py
- Generates realistic retail inventory data
- 50 products across 5 categories
- 365 days of sales/inventory history
- Saves to CSV files for analysis

### optimization.py
- **InventoryOptimizer** class with methods:
  - `calculate_eoq()` - Optimal order quantities
  - `calculate_reorder_point()` - When to reorder
  - `optimize_inventory_levels()` - Total cost minimization
  - `get_recommendations()` - Actionable business insights

### database.py
- MySQL integration (optional)
- Create schema
- Insert/retrieve optimization results
- Production-ready data storage

### analysis.ipynb
- Complete step-by-step analysis
- Data exploration & visualization
- Optimization execution
- Result export to CSV/PNG

---

## Tips for Success

1. **Start with the notebook** - It shows the complete workflow
2. **Modify data parameters** - Change `generate_product_data(100)` for more products
3. **Adjust cost assumptions** - Edit holding_cost, order_cost in generator
4. **Export to BI tools** - Use CSV files in Tableau/Power BI for dashboards
5. **Real data** - Replace generated data with actual retail data

---

## Troubleshooting

**Q: Module not found error?**
A: Make sure `src/` is in Python path. Already done in notebook with:
```python
import sys
sys.path.insert(0, '../src')
```

**Q: MySQL connection failed?**
A: MySQL is optional. Remove database code if not needed.

**Q: Visualization not showing?**
A: Ensure matplotlib backend is set. Add before plotting:
```python
import matplotlib.pyplot as plt
%matplotlib inline  # In Jupyter
```

---

## Project Deliverables

✓ Synthetic retail inventory dataset (50 products, 365 days)
✓ Economic Order Quantity (EOQ) calculations
✓ Reorder Point (ROP) analysis
✓ Inventory level optimization with cost metrics
✓ Business recommendations (Maintain/Reduce/Fast-Moving)
✓ Multiple visualizations and charts
✓ Export-ready CSV files for BI tools
✓ MySQL database module for production use
✓ Complete Jupyter notebook with narrative
✓ Full documentation

---

**Ready to optimize inventory! Happy analyzing! 📊**
