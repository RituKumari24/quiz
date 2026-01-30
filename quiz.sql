CREATE DATABASE IF NOT EXISTS quiz_comp;
USE quiz_comp;

CREATE TABLE questions1 (
    qno_no INT AUTO_INCREMENT PRIMARY KEY,
    qno_desc VARCHAR(1000),
    opt_a VARCHAR(200),
    opt_b VARCHAR(200),
    opt_c VARCHAR(200),
    opt_d VARCHAR(200),
    ans VARCHAR(200)
);

CREATE TABLE participants (
    reg_no INT AUTO_INCREMENT PRIMARY KEY,
    pname VARCHAR(50),
    age_group INT,
    city VARCHAR(50),
    no_of_appearances_made INT
);

CREATE TABLE scores (
    reg_no INT AUTO_INCREMENT PRIMARY KEY,
    participant_name VARCHAR(50),
    scores INT,
    total_correct INT,
    total_wrong INT,
    total_attempted INT
);

SHOW TABLES;

CREATE USER IF NOT EXISTS 'quiz_user'@'localhost' IDENTIFIED BY 'quiz_pass';
GRANT ALL PRIVILEGES ON quiz_comp.* TO 'quiz_user'@'localhost';
FLUSH PRIVILEGES;

INSERT INTO questions1 (qno_no, qno_desc, opt_a, opt_b, opt_c, opt_d, ans)
VALUES (2, 'Who is the current national security advisor of India?', 'Ajit Doval', 'Narendra Modi', 'Manohar Parrikar', 'KK Venugopal', 'Ajit Doval');

SELECT * FROM questions1;

SELECT * FROM participants;


