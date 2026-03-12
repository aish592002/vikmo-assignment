# Vikmo Sales Order & Inventory Management System

## 1. Project Overview

This project is a Sales Order and Inventory Management system built using Django and Django REST Framework.

The system allows admin users to manage products, inventory, and dealers. Dealers can place orders for products, and the system automatically validates stock and updates inventory levels.

Order lifecycle:
Draft → Confirmed → Delivered


## 2. Features Implemented

• Product management (Create, Update, Delete, View)  
• Dealer management  
• Inventory tracking  
• Order creation and management  
• Order status flow (Draft → Confirmed → Delivered)  
• Automatic stock deduction when order is confirmed  
• Stock validation to prevent over-ordering  
• Auto calculation of order totals  


## 3. Tech Stack

Backend: Django  
API Framework: Django REST Framework  
Database: SQLite  
Language: Python  


## 4. Setup Instructions

Step 1: Clone repository

git clone https://github.com/yourusername/vikmo-assignment.git

Step 2: Go to project folder

cd vikmo_project

Step 3: Install dependencies

pip install -r requirements.txt

Step 4: Run migrations

python manage.py makemigrations
python manage.py migrate

Step 5: Run server

python manage.py runserver


## 5. API Endpoints

### Products

GET /api/products/  
POST /api/products/  
GET /api/products/{id}/  
PUT /api/products/{id}/  
DELETE /api/products/{id}/  

### Dealers

GET /api/dealers/  
POST /api/dealers/  
GET /api/dealers/{id}/  
PUT /api/dealers/{id}/  

### Orders

GET /api/orders/  
POST /api/orders/  
GET /api/orders/{id}/  
PUT /api/orders/{id}/  
POST /api/orders/{id}/confirm/  
POST /api/orders/{id}/deliver/  

### Inventory

GET /api/inventory/  
PUT /api/inventory/{product_id}/  


## 6. Assumptions

• Each product has one inventory record  
• Stock is deducted only when order is confirmed  
• Confirmed orders cannot be edited  
• Order status must follow Draft → Confirmed → Delivered