CREATE TABLE products(id INTEGER PRIMARY KEY,name TEXT NOT NULL);
CREATE TABLE sales(id INTEGER PRIMARY KEY,product_id INTEGER REFERENCES products(id),qty INTEGER CHECK(qty>0),unit_price INTEGER CHECK(unit_price>=0));
INSERT INTO products VALUES(1,'Pen'),(2,'Book');
INSERT INTO sales VALUES(1,1,3,10),(2,1,2,10),(3,2,2,50);
