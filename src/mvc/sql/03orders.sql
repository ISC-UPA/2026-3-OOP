
CREATE TABLE orders (
  orderID int AUTO_INCREMENT PRIMARY KEY,
  order_date date NOT NULL,
  employeeID int NOT NULL,
  CONSTRAINT ord_emp FOREIGN KEY (employeeID) REFERENCES employees (employeeID)  
);

CREATE TABLE order_details (
  orderID int NOT NULL,
  productID int NOT NULL,
  price decimal(10,2) NOT NULL,
  quantity smallint NOT NULL CHECK (quantity > 0),
  PRIMARY KEY (orderID, productID),
  CONSTRAINT det_ord FOREIGN KEY (orderID)   REFERENCES orders (orderID) ON DELETE CASCADE,
  CONSTRAINT det_pro FOREIGN KEY (productID) REFERENCES products (productID)  
);

INSERT INTO orders (orderID, order_date, employeeID) VALUES
(10248, '1996-07-04 00:00:00', 5),
(10249, '1996-07-05 00:00:00', 6),
(10250, '1996-07-08 00:00:00', 4),
(10251, '1996-07-08 00:00:00', 3),
(10252, '1996-07-09 00:00:00', 4);
COMMIT;

INSERT INTO order_details (orderID, productID, price, quantity) VALUES
(10248, 11, 14.0000, 12),
(10248, 42, 9.8000, 10),
(10248, 72, 34.8000, 5),
(10249, 14, 18.6000, 9),
(10249, 51, 42.4000, 40),
(10250, 41, 7.7000, 10),
(10250, 51, 42.4000, 35),
(10250, 65, 16.8000, 15),
(10251, 22, 16.8000, 6),
(10251, 57, 15.6000, 15),
(10251, 65, 16.8000, 20),
(10252, 20, 64.8000, 40),
(10252, 33, 2.0000, 25),
(10252, 60, 27.2000, 40);
COMMIT;

-- ---------------------------------------------------------------
ALTER TABLE order_details
  ADD CONSTRAINT Ord_det FOREIGN KEY (orderID) REFERENCES orders (orderID),
  ADD CONSTRAINT det_pro FOREIGN KEY (productID) REFERENCES products (productID);

¿Que opcion es la mas viable?

Opcion 1: Llave compuesta
ALTER TABLE orderdetails
  ADD PRIMARY KEY (OrderID,ProductID);

Opcion 2: llave unica  
ALTER TABLE orderdetails
  ADD column odID int AUTO_INCREMENT PRIMARY KEY;



  