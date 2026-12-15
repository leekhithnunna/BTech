-- Enable output (SQL*Plus or SQL Developer)
SET SERVEROUTPUT ON;

-- Drop existing tables in reverse order of dependency
BEGIN
  DBMS_OUTPUT.PUT_LINE('Dropping existing tables...');
END;
/

DROP TABLE DEPENDENT CASCADE CONSTRAINTS;
DROP TABLE WORKS_ON CASCADE CONSTRAINTS;
DROP TABLE PROJECT CASCADE CONSTRAINTS;
DROP TABLE DEPT_LOCATIONS CASCADE CONSTRAINTS;
DROP TABLE EMPLOYEE CASCADE CONSTRAINTS;
DROP TABLE DEPARTMENT CASCADE CONSTRAINTS;

-- RUN

-- Step 1: Create DEPARTMENT table
BEGIN
  DBMS_OUTPUT.PUT_LINE('Creating DEPARTMENT...');
END;
/
CREATE TABLE DEPARTMENT (
    Dname          VARCHAR2(20),
    Dnumber        NUMBER(1) PRIMARY KEY,
    Mgr_ssn        CHAR(9),
    Mgr_start_date DATE
);

-- Step 2: Create EMPLOYEE table
BEGIN
  DBMS_OUTPUT.PUT_LINE('Creating EMPLOYEE...');
END;
/
CREATE TABLE EMPLOYEE (
    Fname        VARCHAR2(20),
    Minit        CHAR(1),
    Lname        VARCHAR2(20),
    Ssn          CHAR(9) PRIMARY KEY,
    Bdate        DATE,
    Address      VARCHAR2(100),
    Sex          CHAR(1),
    Salary       NUMBER(8,2),
    Super_ssn    CHAR(9),
    Dno          NUMBER(1)
);

-- Step 3: Add FK constraints to EMPLOYEE
BEGIN
  DBMS_OUTPUT.PUT_LINE('Adding EMPLOYEE foreign keys...');
END;
/
ALTER TABLE EMPLOYEE ADD CONSTRAINT fk_supervisor_emp FOREIGN KEY (Super_ssn) REFERENCES EMPLOYEE(Ssn);
ALTER TABLE EMPLOYEE ADD CONSTRAINT fk_dept_emp FOREIGN KEY (Dno) REFERENCES DEPARTMENT(Dnumber);

-- Step 4: Create DEPT_LOCATIONS
BEGIN
  DBMS_OUTPUT.PUT_LINE('Creating DEPT_LOCATIONS...');
END;
/
CREATE TABLE DEPT_LOCATIONS (
    Dnumber   NUMBER(1),
    Dlocation VARCHAR2(50),
    PRIMARY KEY (Dnumber, Dlocation),
    FOREIGN KEY (Dnumber) REFERENCES DEPARTMENT(Dnumber)
);

-- Step 5: Create PROJECT
BEGIN
  DBMS_OUTPUT.PUT_LINE('Creating PROJECT...');
END;
/
CREATE TABLE PROJECT (
    Pname     VARCHAR2(30),
    Pnumber   NUMBER(3) PRIMARY KEY,
    Plocation VARCHAR2(50),
    Dnum      NUMBER(1),
    FOREIGN KEY (Dnum) REFERENCES DEPARTMENT(Dnumber)
);

-- Step 6: Create WORKS_ON
BEGIN
  DBMS_OUTPUT.PUT_LINE('Creating WORKS_ON...');
END;
/
CREATE TABLE WORKS_ON (
    Essn  CHAR(9),
    Pno   NUMBER(3),
    Hours NUMBER(5,1),
    PRIMARY KEY (Essn, Pno),
    FOREIGN KEY (Essn) REFERENCES EMPLOYEE(Ssn),
    FOREIGN KEY (Pno) REFERENCES PROJECT(Pnumber)
);

-- Step 7: Create DEPENDENT
BEGIN
  DBMS_OUTPUT.PUT_LINE('Creating DEPENDENT...');
END;
/
CREATE TABLE DEPENDENT (
    Essn           CHAR(9),
    Dependent_name VARCHAR2(30),
    Sex            CHAR(1),
    Bdate          DATE,
    Relationship   VARCHAR2(20),
    PRIMARY KEY (Essn, Dependent_name),
    FOREIGN KEY (Essn) REFERENCES EMPLOYEE(Ssn)
);

-- Step 8: Insert example records into DEPARTMENT & EMPLOYEE

BEGIN
  DBMS_OUTPUT.PUT_LINE('Inserting sample data...');
END;
/

-- Insert departments first (no FKs here)
INSERT INTO DEPARTMENT VALUES ('Research', 5, '333445555', TO_DATE('1988-05-22','YYYY-MM-DD'));
INSERT INTO DEPARTMENT VALUES ('Administration', 4, '987654321', TO_DATE('1995-01-01','YYYY-MM-DD'));
INSERT INTO DEPARTMENT VALUES ('Headquarters', 1, '888665555', TO_DATE('1981-06-19','YYYY-MM-DD'));

-- Insert top-level manager (has no supervisor)
INSERT INTO EMPLOYEE VALUES ('Alice', 'M', 'Boss', '888665555', TO_DATE('1940-01-01','YYYY-MM-DD'), '100 HQ St, Houston, TX', 'F', 60000, NULL, 1);

-- Insert employees who report to Alice
INSERT INTO EMPLOYEE VALUES ('Franklin', 'T', 'Wong', '333445555', TO_DATE('1955-12-08','YYYY-MM-DD'), '638 Voss, Houston, TX', 'M', 40000, '888665555', 5);
INSERT INTO EMPLOYEE VALUES ('Jennifer', 'S', 'Wallace', '987654321', TO_DATE('1941-06-20','YYYY-MM-DD'), '291 Berry, Bellaire, TX', 'F', 43000, '888665555', 4);

-- Insert employees who report to Franklin
INSERT INTO EMPLOYEE VALUES ('John', 'B', 'Smith', '123456789', TO_DATE('1965-01-09','YYYY-MM-DD'), '731 Fondren, Houston, TX', 'M', 30000, '333445555', 5);
INSERT INTO EMPLOYEE VALUES ('Ramesh', 'K', 'Narayan', '666884444', TO_DATE('1962-09-15','YYYY-MM-DD'), '975 Fire Oak, Humble, TX', 'M', 38000, '333445555', 5);

-- Step 9: View structure of EMPLOYEE
DESC EMPLOYEE;

-- Step 10: View all employee names
SELECT Fname, Minit, Lname FROM EMPLOYEE;

-- Step 11: View employees from HOUSTON
SELECT * FROM EMPLOYEE WHERE Address LIKE '%HOUSTON%';

-- Step 12: Add Phone_no column
ALTER TABLE EMPLOYEE ADD Phone_no VARCHAR2(15);

-- Step 13: Update Phone_no (dummy values)
UPDATE EMPLOYEE
SET Phone_no = CASE 
    WHEN Ssn = '123456789' THEN '9876543210'
    WHEN Ssn = '333445555' THEN '8765432109'
    WHEN Ssn = '987654321' THEN '6543210987'
    WHEN Ssn = '666884444' THEN '5432109876'
    ELSE NULL END;

-- Step 14: View updated structure
DESC EMPLOYEE;

-- Step 15: View full employee table
SELECT * FROM EMPLOYEE;

-- Step 16: Delete employees from HUMBLE
DELETE FROM EMPLOYEE WHERE Address LIKE '%HUMBLE%';

-- Step 17: View employee table after deletion
SELECT * FROM EMPLOYEE;

-- Step 18: Rename EMPLOYEE to EMPLOYEE1
ALTER TABLE EMPLOYEE RENAME TO EMPLOYEE_TEMP;

-- Step 19: View EMPLOYEE1 structure
DESC EMPLOYEE_TEMP;

-- Step 20: Drop EMPLOYEE1 (after FK handling if needed)
-- DROP TABLE EMPLOYEE1 CASCADE CONSTRAINTS;
