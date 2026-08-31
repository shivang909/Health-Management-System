-- Health Management System database schema
-- This file contains STRUCTURE ONLY. It intentionally contains no real patient/doctor/admin data.

CREATE DATABASE IF NOT EXISTS health_management_system;
USE health_management_system;

CREATE TABLE IF NOT EXISTS category (
    name VARCHAR(100) PRIMARY KEY,
    description TEXT
);

CREATE TABLE IF NOT EXISTS admin (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(255) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    mobile VARCHAR(20),
    role VARCHAR(50)
);

CREATE TABLE IF NOT EXISTS doctor (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(255) NOT NULL UNIQUE,
    mobile VARCHAR(20),
    department VARCHAR(100),
    specilization VARCHAR(150),
    address TEXT,
    password VARCHAR(255) NOT NULL
);

CREATE TABLE IF NOT EXISTS add_patient (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(255) NOT NULL UNIQUE,
    mobile VARCHAR(20),
    f_name VARCHAR(100),
    m_name VARCHAR(100),
    aadhar VARCHAR(30),
    address TEXT,
    gender VARCHAR(30),
    password VARCHAR(255) NOT NULL,
    health_id VARCHAR(50)
);

CREATE TABLE IF NOT EXISTS appoint (
    id INT AUTO_INCREMENT PRIMARY KEY,
    pname VARCHAR(100),
    dob VARCHAR(50),
    gender VARCHAR(30),
    mobile VARCHAR(20),
    email VARCHAR(255),
    city VARCHAR(100),
    newp VARCHAR(255),
    date VARCHAR(50),
    time VARCHAR(50),
    service VARCHAR(255),
    status VARCHAR(50),
    remarks VARCHAR(255),
    d_id INT
);

CREATE TABLE IF NOT EXISTS diagnose_patient (
    id INT AUTO_INCREMENT PRIMARY KEY,
    par_id VARCHAR(100),
    h_id VARCHAR(50),
    d_id VARCHAR(50),
    dob VARCHAR(50),
    current_date VARCHAR(50),
    current_time VARCHAR(50),
    disease TEXT,
    treatment TEXT,
    remarks TEXT
);

CREATE TABLE IF NOT EXISTS bill (
    id INT AUTO_INCREMENT PRIMARY KEY,
    pname VARCHAR(100),
    age VARCHAR(20),
    address TEXT,
    phone VARCHAR(20),
    email VARCHAR(255),
    treatment TEXT,
    consultation_fee DECIMAL(10,2),
    room_charge DECIMAL(10,2),
    medication_charge DECIMAL(10,2),
    additional_charges DECIMAL(10,2),
    subtotal DECIMAL(10,2),
    tax DECIMAL(10,2),
    grand_total DECIMAL(10,2),
    bill_date VARCHAR(50),
    payment_method VARCHAR(50),
    patient_id VARCHAR(50)
);
