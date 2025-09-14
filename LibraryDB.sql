create database library;
use library;
create table Book (
BID int auto_increment primary key,
title varchar(100),
author varchar(100),
is_borrowed boolean
);
create table Category(
CID int auto_increment primary key,
category varchar(100),
book_id int,
foreign key(book_id) references Book(BID)
);
create table Customer(
customer_id int auto_increment primary key ,
name varchar(100),
email varchar(100),
phone varchar(100),
address varchar(100)
);
create table Borrow (
BID int ,
customer_id int ,
primary key(BID, customer_id),
foreign key(BID) references Book(BID) ,
foreign key(customer_id) references Customer(customer_id) 
);

use library;
select * from book;
select * from category;