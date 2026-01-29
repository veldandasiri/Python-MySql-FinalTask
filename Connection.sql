CREATE database contact;
use contact;

create table contact (
    person_id int auto_increment primary key,
    person_name varchar(50)not null,
	mobile_number bigint not null, CHECK (Mobile_Number REGEXP '^[0-9]{10}$'),
    email_id varchar(50) not null, check (email_id like "%@%")
);

CREATE TABLE Notes(
	Note_id INT AUTO_INCREMENT PRIMARY KEY,
    Title VARCHAR(50) NOT NULL,
    Content TEXT NOT NULL,
    Create_Date DATETIME DEFAULT CURRENT_TIMESTAMP
);