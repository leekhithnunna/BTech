-- 1. CREATE TABLE (Initial Creation)
CREATE TABLE EMPLOYEE (
  Fname      VARCHAR2(15),
  Minit      CHAR(1),
  Lname      VARCHAR2(15),
  Ssn        CHAR(9),
  Bdate      DATE,
  Address    VARCHAR2(30),
  Sex        CHAR(1),
  Salary     NUMBER(10,2),
  Super_ssn  CHAR(9),
  Dno        NUMBER
);

DESC EMPLOYEE;

-- 2. ADDING A SINGLE COLUMN
ALTER TABLE EMPLOYEE ADD (phone_no CHAR(20));

DESC EMPLOYEE;

-- 3. ADDING MULTIPLE COLUMNS
ALTER TABLE EMPLOYEE ADD (
  Bonus NUMBER(7),
  Experience NUMBER(5)
);

DESC EMPLOYEE;

-- 4. DROPPING A COLUMN (drop the phone number column)
ALTER TABLE EMPLOYEE DROP COLUMN phone_no;

DESC EMPLOYEE;

-- 5. MODIFYING EXISTING COLUMNS (change Fname size)
ALTER TABLE EMPLOYEE MODIFY (Fname VARCHAR2(25));

DESC EMPLOYEE;

-- 6. RENAMING A COLUMN (Address → Location)
ALTER TABLE EMPLOYEE RENAME COLUMN Address TO Location;

DESC EMPLOYEE;

-- 7. RENAMING THE TABLE (EMPLOYEE → EMPLOYEE1)
RENAME EMPLOYEE TO EMPLOYEE1;

DESC EMPLOYEE1;

-- 8. TRUNCATE TABLE (remove all rows, keep structure)
TRUNCATE TABLE EMPLOYEE1;

-- Table data cleared; structure is the same.
DESC EMPLOYEE1;

-- 9. DROP TABLE (remove entire table structure)
DROP TABLE EMPLOYEE1;

-- Trying to DESC now will give an error, table doesn't exist.
-- DESC EMPLOYEE1;
