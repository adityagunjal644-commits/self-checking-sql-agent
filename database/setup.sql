DROP DATABASE IF EXISTS sql_agent;
CREATE DATABASE sql_agent;
USE sql_agent;

CREATE TABLE customers (
  id INT PRIMARY KEY, name VARCHAR(50), city VARCHAR(30)
);

CREATE TABLE accounts (
  id INT PRIMARY KEY, customer_id INT,
  account_type VARCHAR(20), balance DECIMAL(12,2),
  FOREIGN KEY (customer_id) REFERENCES customers(id)
);

CREATE TABLE transactions (
  id INT PRIMARY KEY, account_id INT, txn_date DATE,
  txn_type VARCHAR(10), category VARCHAR(30), amount DECIMAL(10,2),
  FOREIGN KEY (account_id) REFERENCES accounts(id)
);

INSERT INTO customers
WITH RECURSIVE s(n) AS (SELECT 1 UNION ALL SELECT n+1 FROM s WHERE n < 20)
SELECT n,
  ELT(n,'Amit','Priya','Rahul','Sneha','Vikram','Anjali','Rohan','Pooja',
        'Karan','Neha','Arjun','Kavya','Sahil','Isha','Nikhil','Meera',
        'Varun','Divya','Omkar','Tanvi'),
  ELT(1 + n % 4, 'Nashik','Pune','Mumbai','Nagpur')
FROM s;

INSERT INTO accounts
WITH RECURSIVE s(n) AS (SELECT 1 UNION ALL SELECT n+1 FROM s WHERE n < 30)
SELECT n, 1 + (n-1) % 20,
  ELT(1 + n % 3, 'savings','current','credit'),
  5000 + (n * 7919) % 95000
FROM s;

INSERT INTO transactions
WITH RECURSIVE s(n) AS (SELECT 1 UNION ALL SELECT n+1 FROM s WHERE n < 500)
SELECT n,
  1 + CRC32(n) % 30,
  DATE_ADD('2026-01-01', INTERVAL (n * 37) % 350 DAY),
  IF(n % 7 = 0, 'credit', 'debit'),
  IF(n % 7 = 0, 'salary',
     ELT(1 + CRC32(CONCAT('c', n)) % 5, 'food','rent','travel','shopping','bills')),
  IF(n % 7 = 0, 30000 + (n * 131) % 40000, 100 + (n * 197) % 9000)
FROM s;

SELECT COUNT(*) AS total_transactions FROM transactions;