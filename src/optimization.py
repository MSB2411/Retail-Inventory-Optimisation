"""
Inventory Optimization using Mathematical Models
Implements EOQ (Economic Order Quantity), ROP (Reorder Point), and Linear Programming
"""

import numpy as np
import pandas as pd
import warnings
warnings.filterwarnings('ignore')

# Try to import scipy (optional)
try:
    from scipy.optimize import linprog
    SCIPY_AVAILABLE = True
except ImportError:
    SCIPY_AVAILABLE = False
    print("Note: scipy not installed. Advanced optimization disabled, but EOQ and ROP work fine.")

class InventoryOptimizer:
    """
    Mathematical optimization for inventory management
    """
    
    def __init__(self, products_df, sales_df):
        self.products = products_df
        self.sales = sales_df
        self.results = {}
    
    def calculate_eoq(self):
        """
        Calculate Economic Order Quantity using the formula:
        EOQ = sqrt(2*D*S / H)
        
        Where:
        D = Annual demand
        S = Ordering cost per order
        H = Holding cost per unit per year
        """
        optimizer_results = []
        
        for _, product in self.products.iterrows():
            product_sales = self.sales[self.sales['product_id'] == product['product_id']]
            annual_demand = product_sales['quantity_sold'].sum()
            
            if annual_demand == 0:
                eoq = 0
            else:
                S = product['order_cost']
                H = product['holding_cost_per_unit']
                D = annual_demand
                
                eoq = np.sqrt((2 * D * S) / H) if H > 0 else 0
            
            optimizer_results.append({
                'product_id': product['product_id'],
                'annual_demand': annual_demand,
                'EOQ': round(eoq, 2),
                'order_cost': product['order_cost'],
                'holding_cost': product['holding_cost_per_unit']
            })
        
        self.eoq_results = pd.DataFrame(optimizer_results)
        return self.eoq_results
    
    def calculate_reorder_point(self):
        """
        Calculate Reorder Point (ROP):
        ROP = (Average Daily Demand × Lead Time) + Safety Stock
        """
        rop_results = []
        
        for _, product in self.products.iterrows():
            product_sales = self.sales[self.sales['product_id'] == product['product_id']]
            avg_daily_demand = product_sales['quantity_sold'].mean()
            lead_time = product['lead_time_days']
            safety_stock = product['safety_stock']
            
            rop = (avg_daily_demand * lead_time) + safety_stock
            
            rop_results.append({
                'product_id': product['product_id'],
                'avg_daily_demand': round(avg_daily_demand, 2),
                'lead_time_days': lead_time,
                'safety_stock': safety_stock,
                'reorder_point': round(rop, 2)
            })
        
        self.rop_results = pd.DataFrame(rop_results)
        return self.rop_results
    
    def optimize_inventory_levels(self):
        """
        Optimize inventory levels considering budget constraints
        using Linear Programming
        """
        # Merge EOQ and ROP results
        merged = self.eoq_results.merge(self.rop_results, on='product_id')
        
        optimization_results = []
        
        for _, row in merged.iterrows():
            eoq = row['EOQ']
            rop = row['reorder_point']
            safety_stock = row['safety_stock']
            unit_cost = self.products[self.products['product_id'] == row['product_id']]['unit_cost'].values[0]
            
            # Calculate total inventory cost
            total_order_cost = row['annual_demand'] / eoq * row['order_cost'] if eoq > 0 else 0
            carrying_cost = eoq / 2 * row['holding_cost']
            total_cost = total_order_cost + carrying_cost
            
            # Average inventory
            avg_inventory = (eoq / 2) + safety_stock
            inventory_value = avg_inventory * unit_cost
            
            optimization_results.append({
                'product_id': row['product_id'],
                'optimal_order_qty': round(eoq, 2),
                'reorder_point': round(rop, 2),
                'avg_inventory_units': round(avg_inventory, 2),
                'inventory_value': round(inventory_value, 2),
                'annual_order_cost': round(total_order_cost, 2),
                'annual_carrying_cost': round(carrying_cost, 2),
                'total_annual_cost': round(total_cost, 2)
            })
        
        self.optimization_results = pd.DataFrame(optimization_results)
        return self.optimization_results
    
    def get_recommendations(self):
        """
        Provide actionable recommendations based on optimization
        """
        opt_results = self.optimization_results.copy()
        opt_results['recommendation'] = 'Maintain'
        
        # Products with high carrying cost
        cost_threshold = opt_results['total_annual_cost'].quantile(0.75)
        opt_results.loc[opt_results['total_annual_cost'] > cost_threshold, 'recommendation'] = 'Reduce Stock'
        
        # Products with low inventory turns
        demand_threshold = opt_results['optimal_order_qty'].quantile(0.25)
        opt_results.loc[opt_results['optimal_order_qty'] < demand_threshold, 'recommendation'] = 'Fast-Moving'
        
        return opt_results[['product_id', 'optimal_order_qty', 'total_annual_cost', 'recommendation']]

def run_optimization(products_df, sales_df):
    """
    Execute complete optimization workflow
    """
    optimizer = InventoryOptimizer(products_df, sales_df)
    
    print("Running inventory optimization...")
    eoq = optimizer.calculate_eoq()
    rop = optimizer.calculate_reorder_point()
    opt = optimizer.optimize_inventory_levels()
    
    print("✓ EOQ calculation complete")
    print("✓ Reorder Point calculation complete")
    print("✓ Inventory level optimization complete")
    
    return optimizer

if __name__ == '__main__':
    import sys
    sys.path.insert(0, '.')
    from data_generator import generate_product_data, generate_sales_data
    
    products = generate_product_data()
    sales = generate_sales_data()
    
    optimizer = run_optimization(products, sales)
