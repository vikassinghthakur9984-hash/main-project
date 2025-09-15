CREATE TABLE products (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    image VARCHAR(255)
);

CREATE TABLE orders (
    id INT AUTO_INCREMENT PRIMARY KEY,
    product_id INT,
    FOREIGN KEY (product_id) REFERENCES products(id)
);

SELECT * FROM products;
SELECT * FROM orders;
INSERT INTO products (name, price, image)
VALUES ('Laptop', 59999.00, 'laptop.jpg');

SELECT * FROM products;
CREATE TABLE new_table AS
SELECT * FROM products;