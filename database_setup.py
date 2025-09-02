"""
Database setup script for CRM chatbot demo
Creates SQLite database with sample CRM data
"""

import sqlite3
import pandas as pd
from datetime import datetime, timedelta
import random

def create_database():
    """Create SQLite database with CRM tables and sample data"""
    
    # Connect to SQLite database (creates if doesn't exist)
    conn = sqlite3.connect('crm_demo.db')
    cursor = conn.cursor()
    
    # Create customers table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS customers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE,
            company TEXT,
            phone TEXT,
            status TEXT DEFAULT 'lead',
            priority INTEGER DEFAULT 1,
            created_date DATE,
            last_contact DATE,
            notes TEXT
        )
    ''')
    
    # Create interactions table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS interactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_id INTEGER,
            interaction_type TEXT,
            date DATE,
            notes TEXT,
            outcome TEXT,
            follow_up_date DATE,
            FOREIGN KEY (customer_id) REFERENCES customers (id)
        )
    ''')
    
    # Create sales table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS sales (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_id INTEGER,
            deal_name TEXT,
            value REAL,
            stage TEXT,
            probability INTEGER,
            close_date DATE,
            created_date DATE,
            FOREIGN KEY (customer_id) REFERENCES customers (id)
        )
    ''')
    
    # Sample customer data
    customers_data = [
        ('John Smith', 'john.smith@techcorp.com', 'TechCorp Inc', '+1-555-0101', 'prospect', 3, '2024-01-15', '2024-01-20', 'Interested in enterprise solution'),
        ('Sarah Johnson', 'sarah.j@innovate.com', 'Innovate Solutions', '+1-555-0102', 'qualified', 2, '2024-01-10', '2024-01-18', 'Ready for demo, budget approved'),
        ('Mike Chen', 'mike.chen@startup.io', 'StartupIO', '+1-555-0103', 'lead', 1, '2024-01-25', '2024-01-25', 'Early stage startup, needs nurturing'),
        ('Emily Davis', 'emily@globalcorp.com', 'Global Corp', '+1-555-0104', 'customer', 4, '2023-12-01', '2024-01-15', 'Existing customer, renewal due soon'),
        ('David Wilson', 'david.w@midsize.com', 'MidSize Co', '+1-555-0105', 'prospect', 2, '2024-01-20', '2024-01-22', 'Decision maker, technical evaluation'),
        ('Lisa Brown', 'lisa.brown@enterprise.com', 'Enterprise Ltd', '+1-555-0106', 'qualified', 3, '2024-01-12', '2024-01-19', 'Large deal, multiple stakeholders'),
        ('Tom Anderson', 'tom@smallbiz.com', 'SmallBiz', '+1-555-0107', 'lead', 1, '2024-01-28', '2024-01-28', 'Price sensitive, needs ROI justification'),
        ('Rachel Green', 'rachel@techstart.com', 'TechStart', '+1-555-0108', 'prospect', 2, '2024-01-18', '2024-01-21', 'Technical team interested, needs approval')
    ]
    
    # Insert customers
    cursor.executemany('''
        INSERT OR REPLACE INTO customers (name, email, company, phone, status, priority, created_date, last_contact, notes)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', customers_data)
    
    # Sample interactions data
    interactions_data = [
        (1, 'call', '2024-01-20', 'Initial discovery call. Discussed current pain points with legacy system.', 'positive', '2024-01-27'),
        (2, 'email', '2024-01-18', 'Sent product demo link and case studies. Response was very positive.', 'positive', '2024-01-25'),
        (2, 'demo', '2024-01-15', 'Product demonstration went well. Team was impressed with features.', 'positive', '2024-01-22'),
        (3, 'call', '2024-01-25', 'First contact. Company is in early stage, needs education on benefits.', 'neutral', '2024-02-01'),
        (4, 'meeting', '2024-01-15', 'Quarterly business review. Discussed expansion opportunities.', 'positive', '2024-04-15'),
        (5, 'email', '2024-01-22', 'Sent technical documentation. Waiting for IT team review.', 'pending', '2024-01-29'),
        (6, 'call', '2024-01-19', 'Stakeholder alignment call. Multiple departments involved.', 'positive', '2024-01-26'),
        (7, 'email', '2024-01-28', 'Initial outreach. Company interested but concerned about pricing.', 'neutral', '2024-02-04'),
        (8, 'demo', '2024-01-21', 'Technical demo for development team. Very engaged audience.', 'positive', '2024-01-28')
    ]
    
    # Insert interactions
    cursor.executemany('''
        INSERT OR REPLACE INTO interactions (customer_id, interaction_type, date, notes, outcome, follow_up_date)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', interactions_data)
    
    # Sample sales data
    sales_data = [
        (1, 'TechCorp Enterprise License', 50000.0, 'proposal', 60, '2024-03-15', '2024-01-15'),
        (2, 'Innovate Solutions Platform', 75000.0, 'negotiation', 80, '2024-02-28', '2024-01-10'),
        (3, 'StartupIO Starter Package', 15000.0, 'discovery', 30, '2024-04-30', '2024-01-25'),
        (4, 'Global Corp Renewal', 120000.0, 'renewal', 90, '2024-03-01', '2023-12-01'),
        (5, 'MidSize Co Implementation', 35000.0, 'evaluation', 50, '2024-03-30', '2024-01-20'),
        (6, 'Enterprise Ltd Multi-Year', 200000.0, 'proposal', 70, '2024-04-15', '2024-01-12'),
        (7, 'SmallBiz Basic Package', 8000.0, 'discovery', 25, '2024-05-15', '2024-01-28'),
        (8, 'TechStart Developer License', 25000.0, 'evaluation', 45, '2024-04-01', '2024-01-18')
    ]
    
    # Insert sales
    cursor.executemany('''
        INSERT OR REPLACE INTO sales (customer_id, deal_name, value, stage, probability, close_date, created_date)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', sales_data)
    
    conn.commit()
    conn.close()
    
    print("Database created successfully with sample CRM data!")

if __name__ == "__main__":
    create_database()
