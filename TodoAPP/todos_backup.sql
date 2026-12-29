PRAGMA foreign_keys=OFF;
BEGIN TRANSACTION;
CREATE TABLE todos (
	id INTEGER NOT NULL, 
	title VARCHAR, 
	description VARCHAR, 
	priority INTEGER, 
	complete BOOLEAN, 
	PRIMARY KEY (id)
);
INSERT INTO todos VALUES(1,'Go to Store','To Pick up eggs',4,NULL),
  (2,'Haircut','Need to get length 1mm',3,NULL),
  (3,'feed dog','Make sure use new brand',5,NULL),
  (4,'Water Plant','Inside and Outside Plants',4,NULL),
  (5,'Learn something new','Learn to program',5,NULL),
  (6,'shower','You have not showered in days',5,NULL);
CREATE INDEX ix_todos_id ON todos (id);
COMMIT;
