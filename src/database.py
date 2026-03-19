"""
MySQL Database Integration
Handles data storage and retrieval for inventory management
"""

import mysql.connector
from mysql.connector import Error
import pandas as pd
import os

class InventoryDatabase:
    """
    MySQL database connection and operations
    """
    
    def __init__(self, host='localhost', user='root', password='', database='retail_inventory'):
        """
        Initialize database connection
        """
        self.host = host
        self.user = user
        self.password = password
        self.database = database
        self.connection = None
    
    def connect(self):
        """
        Establish database connection
        """
        try:
            self.connection = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database
            )
            print(f"✓ Connected to database: {self.database}")
            return True
        except Error as e:
            print(f"Error: {e}")
            return False
    
    def create_tables(self):
        """
        Create necessary tables for inventory management
        """
        if not self.connection:
            return False
        
        cursor = self.connection.cursor()
        
        # Products table
        create_products = """
        CREATE TABLE IF NOT EXISTS products (
            product_id VARCHAR(10) PRIMARY KEY,
            product_name VARCHAR(100),
            category VARCHAR(50),
            unit_cost FLOAT,
            holding_cost_per_unit FLOAT,
            order_cost FLOAT,
            lead_time_days INT,
            reorder_point INT,
            safety_stock INT
        )
        """
        
        # Sales table
        create_sales = """
        CREATE TABLE IF NOT EXISTS sales (
            sale_id INT AUTO_INCREMENT PRIMARY KEY,
            product_id VARCHAR(10),
            date DATE,
            quantity_sold INT,
            price FLOAT,
            FOREIGN KEY (product_id) REFERENCES products(product_id)
        )
        """
        
        # Inventory table
        create_inventory = """
        CREATE TABLE IF NOT EXISTS inventory (
            inventory_id INT AUTO_INCREMENT PRIMARY KEY,
            product_id VARCHAR(10),
            date DATE,
            opening_stock INT,
            inbound_qty INT,
            outbound_qty INT,
            closing_stock INT,
            warehouse_id VARCHAR(10),
            FOREIGN KEY (product_id) REFERENCES products(product_id)
        )
        """
        
        # Optimization results table
        create_optimization = """
        CREATE TABLE IF NOT EXISTS optimization_results (
            result_id INT AUTO_INCREMENT PRIMARY KEY,
            product_id VARCHAR(10),
            optimal_order_qty FLOAT,
            reorder_point FLOAT,
            avg_inventory_units FLOAT,
            inventory_value FLOAT,
            annual_order_cost FLOAT,
            annual_carrying_cost FLOAT,
            total_annual_cost FLOAT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (product_id) REFERENCES products(product_id)
        )
        """
        
        try:
            cursor.execute(create_products)
            cursor.execute(create_sales)
            cursor.execute(create_inventory)
            cursor.execute(create_optimization)
            self.connection.commit()
            print("✓ Database tables created successfully")
            return True
        except Error as e:
            print(f"Error creating tables: {e}")
            return False
        finally:
            cursor.close()
    
    def insert_products(self, df):
        """
        Insert product data into database
        """
        if not self.connection:
            return False
        
        cursor = self.connection.cursor()
        
        try:
            for _, row in df.iterrows():
                sql = """INSERT INTO products (product_id, product_name, category, unit_cost, 
                         holding_cost_per_unit, order_cost, lead_time_days, reorder_point, safety_stock)
                         VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)"""
                
                values = (row['product_id'], row['product_name'], row['category'], 
                         row['unit_cost'], row['holding_cost_per_unit'], row['order_cost'],
                         row['lead_time_days'], row['reorder_point'], row['safety_stock'])
                
                cursor.execute(sql, values)
            
            self.connection.commit()
            print(f"✓ Inserted {len(df)} products")
            return True
        except Error as e:
            print(f"Error inserting products: {e}")
            return False
        finally:
            cursor.close()
    
    def insert_optimization_results(self, df):
        """
        Insert optimization results into database
        """
        if not self.connection:
            return False
        
        cursor = self.connection.cursor()
        
        try:
            for _, row in df.iterrows():
                sql = """INSERT INTO optimization_results 
                         (product_id, optimal_order_qty, reorder_point, avg_inventory_units,
                          inventory_value, annual_order_cost, annual_carrying_cost, total_annual_cost)
                         VALUES (%s, %s, %s, %s, %s, %s, %s, %s)"""
                
                values = (row['product_id'], row['optimal_order_qty'], row['reorder_point'],
                         row['avg_inventory_units'], row['inventory_value'],
                         row['annual_order_cost'], row['annual_carrying_cost'], row['total_annual_cost'])
                
                cursor.execute(sql, values)
            
            self.connection.commit()
            print(f"✓ Inserted {len(df)} optimization results")
            return True
        except Error as e:
            print(f"Error inserting optimization results: {e}")
            return False
        finally:
            cursor.close()
    
    def disconnect(self):
        """
        Close database connection
        """
        if self.connection:
            self.connection.close()
            print("✓ Database connection closed")
