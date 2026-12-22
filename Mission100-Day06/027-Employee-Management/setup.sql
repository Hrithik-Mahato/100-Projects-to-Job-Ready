CREATE TABLE employees(id INTEGER PRIMARY KEY, name TEXT NOT NULL, salary INTEGER CHECK(salary>=0));
INSERT INTO employees VALUES(1,'Asha',20000),(2,'Ravi',18000),(3,'Neha',22000);
UPDATE employees SET salary=25000 WHERE id=1;
DELETE FROM employees WHERE id=2;
