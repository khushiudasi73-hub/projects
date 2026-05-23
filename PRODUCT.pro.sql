create database stock;
use stock;
CREATE TABLE products (
    product_id INT AUTO_INCREMENT PRIMARY KEY,
    product_name VARCHAR(255) NOT NULL,
    brand_name VARCHAR(100),
    category VARCHAR(100),
    price DECIMAL(10, 2) NOT NULL,
    stock_quantity INT DEFAULT 0,
    product_description TEXT,
    sku_code VARCHAR(50) UNIQUE,
    added_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_active BOOLEAN DEFAULT TRUE
);
INSERT INTO Products (product_name, brand_name, category, price, stock_quantity, product_description, sku_code, is_active)
VALUES
('iPhone 15 Pro', 'Apple', 'Electronics', 129900.00, 50, 'Latest titanium build with A17 Pro chip.', 'IP15P-001', TRUE),
('Galaxy S24 Ultra', 'Samsung', 'Electronics', 124999.00, NULL, 'AI-powered smartphone with S-Pen.', 'GXS24-002', TRUE),
('MacBook Air M2', 'Apple', 'Laptops', 95000.00, 30, 'Supercharged by M2 chip, 13.6-inch Liquid Retina display.', 'MBA-M2-003', TRUE),
('WH-1000XM5', 'Sony', 'Audio', 29990.00, 100, 'Industry leading noise cancelling headphones.', 'SNY-XM5-004', TRUE),
('Kindle Paperwhite', 'Amazon', NULL, 14999.00, 200, '6.8-inch display and adjustable warm light.', 'KNDL-PW-005', TRUE),
('Running Shoes', 'Nike', 'Footwear', 7500.00, 150, 'Lightweight breathable mesh for long runs.', 'NK-RUN-006', TRUE),
('Cotton Slim Fit Shirt', 'Peter England', 'Fashion', 1599.00, 500, 'Formal white cotton shirt for office wear.', 'PE-SH-007', FALSE),
('Galaxy Watch 6', 'Samsung', 'Wearables', 32000.00, 80, 'Advanced health monitoring and sleep tracking.', 'GW6-ST-008', TRUE),
('Noise Cancelling Earbuds', 'Bose', 'Audio', 24000.00, 60, 'Compact earbuds with world-class quiet.', 'BSE-QC-009', TRUE),
('Gaming Chair', 'Green Soul', 'Furniture', 18500.00, 25, 'Ergonomic high-back chair for long gaming hours.', 'GS-GC-010', FALSE),
('Mechanical Keyboard', 'Logitech', 'Accessories', 8999.00, 120, 'Tactile quiet switches with backlit keys.', 'LOGI-K-011', TRUE),
('Smart LED TV 55"', 'LG', 'Home Appliances', 55000.00, 40, '4K Ultra HD Smart LED TV with WebOS.', 'LG-TV-012', TRUE),
('Instant Pot Duo', 'Instant Pot', 'Kitchen', 12500.00, 75, '7-in-1 electric pressure cooker and slow cooker.', 'IP-DUO-013', FALSE),
('Yoga Mat 6mm', 'Boldfit', 'Fitness', 999.00, 300, 'Anti-slip extra thick exercise mat.', 'BF-YM-014', TRUE),
('Backpack 30L', 'Wildcraft', 'Travel', 2499.00, 400, 'Water-resistant travel backpack with 3 compartments.', 'WC-BP-015', TRUE);
select * from products;
-- AIRTHMETIC OPERATOR
-- DISPLAY PRODUCT NAME, PRICE AND PRICE AFTER ADDING 18%GST
select product_name, price, (price*0.18) as price_after_gst from products;
-- SHOW PRODUCT NAME AND DISCOUNTED PRICE AFTER GIVING 10% DISCOUNT
select product_name, price, price-(price*0.10) as after_discount from products;
-- FIND TOTAL STOCK VALUE OF EACH PRODUCT 
select stock_quantity, price, (price*stock_quantity) as total_stock from products;
-- USE IFNULL IN THE ABOVE QUERY
select stock_quantity, price, (price*ifnull(stock_quantity,'no stock')) as total_stock from products;
-- DISPLAY PRODUCT NAMEAND INCREASE THE PRICE BY ₹5000
select product_name, price+5000 from products;
-- FIND PRODUCTS WHERE STOCK QUANTITY DOUBLED WOULD BECOME GREATER THAN 200
select product_name, stock_quantity, stock_quantity*2 from products where stock_quantity*2>=200;
-- DISPLAY PRODUCT NAME AND 6 MONTH MONTHLY EMI
select product_name, price, price/6 as EMI from products;
-- DISPLAY PRODUCT NAME AND FINAL AMOUNT AFTER ADDING 12%GST AND SUBTRACTING ₹1000 DISCOUNT
select product_name, price, (price*0.12) as GST, price+(price*0.12)-1000 as final_amount_with_discount from products;
-- FIND THE DIFFERENCE BETWEEN ORIGINAL PRICE AND DISCOUNTED PRICE AFTER 20% OFF
select product_name, (price*0.20) as discount, price-price-(price*0.20) as difference from products;
-- FIND ALL PRODUCTS THAT STARTS WITH GALAXY
-- 1. Find all products that start with 'Galaxy':
select * from products where product_name like "Galaxy%";
-- 2. Find products where the name ends with '5':
select * from products where product_name like "%5";
-- 3. Find any product that has the word 'Pro' anywhere in its name:
select * from products where product_name like "%Pro%";
-- 4. Find products that start with 'i' and end with 'o' (like iPhone 15 Pro):
select * from products where product_name like "i%o";
-- 5. Find all products that belong to the Apple brand using the SKU prefix 'IP':
select * from products where brand_name='Apple' and sku_code like 'IP%';
-- 6. Search for products that mention 'titanium' in their description:
select * from products where product_description like '%titanium%';



