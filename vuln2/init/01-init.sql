CREATE DATABASE IF NOT EXISTS ctf_db;
USE ctf_db;

CREATE TABLE products (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    description TEXT,
    price DECIMAL(10,2),
    icon VARCHAR(10)
);

INSERT INTO products (name, description, price, icon) VALUES 
('Gaming Laptop', 'High performance laptop with RTX 4090.', 2500.00, 'laptop'),
('Smartphone Pro', 'Latest smartphone with amazing camera.', 999.00, 'smartphone'),
('Wireless Earbuds', 'Noise cancelling bluetooth earbuds.', 150.00, 'earbuds'),
('Smart Watch', 'Fitness tracker and heart rate monitor.', 200.00, ''),
('Mechanical Keyboard', 'RGB backlit mechanical keyboard.', 120.00, 'keyboard'),
('Curved Monitor', '34-inch ultrawide curved display.', 450.00, '');

CREATE TABLE hidden_flags (
    id INT AUTO_INCREMENT PRIMARY KEY,
    flag_name VARCHAR(50),
    flag_value VARCHAR(100)
);
INSERT INTO hidden_flags (flag_name, flag_value) VALUES ('Challenge2', 'FLAG{VulnZ0n_B1ind_SQLi_M4st3r_L1k3}');

CREATE USER 'ctf_user'@'%' IDENTIFIED WITH mysql_native_password BY 'ctf_password';
GRANT SELECT ON ctf_db.* TO 'ctf_user'@'%';
FLUSH PRIVILEGES;