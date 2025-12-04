import sqlite3
from datetime import datetime, timedelta
import os
import uuid

class DatabaseManager:
    def __init__(self,db_path='loan_management.db'):
        self.db_path = db_path
        self.create_tables()

    def connection(self):
        return sqlite3.connect(self.db_path)
    
    def create_tables(self):
        with self.get_connection() as conn:
            cursor = conn.cursor()

            #Admins table 
            cursor.execute('''CREATE TABLE IF NOT EXISTS admins (
                           id TEXT PRIMARY KEY,
                           username TEXT UNIQUE NOT NULL,
                           email TEXT UNIQUE NOT NULL, 
                           password_hush TEXT NOT NULL,
                           is_active BOOLEAN DEFAULT,
                           is_superadmin BOOLEAN DEFAULT 0,
                           last_login DATETIME,
                           reset_token TEXT,
                           reset_token_expiry DATETIME
                           )''')
            #CLIENTS TABLE
            cursor.execute('''CREATE TABLE IF NOT EXISTS clients(
                           id TEXT PRIMARY KEY,
                           full_name TEXT NOT NULL,
                           phone_number TEXT UNIQUE NOT NULL,
                           email TEXT,
                           id_number TEXT UNIQUE NOT NULL,
                           profile_picture TEXT,
                           address TEXT,
                           ocupation TEXT,
                           date_registered DATETIME DEFAULT CURRENT_TIMESTAMP
                            )''')
            #LOAN TYPES TABLE 
            cursor.execute('''CREATE TABLE IF NOT EXISTS loan_types (
                           id TEXT PRIMARY KEY,
                           name = TEXT NOT NULL,
                           payment_frequency TEXT NOT NULL, 
                           interest_rate REAL NOT NULL)''')
            #LOANS TABLE
            cursor.execute('''CREATE TABLE IF NOT EXISTS loans(
                           id TEXT PRIMARY KEY,
                           client_id TEXT NOT NULL
                           loan_type_id TEXT NOT NULL,
                           principal_amount REAL NOT NULL,
                           total_amount REAL NOT NULL,
                           interest_rate REAL NOT NULL,
                           start_date DATETIME DEFAULT CURRENT_TIMESTAMP,
                           due_date DATETIME NOT NULL,
                           status TEXT DEFAULT 'ACTIVE', 
                           FOREIGN KEY(client_id) REFERENCES clients(id),
                           FOREIGN KEY(loan_type_id) REFERENCES loan_types(id))''')
            #payments table
            cursor.execute('''CREATE TABLE IF NOT EXISTS payments (
                           id TEXT PRIMARY KEY,
                           loan_amount TEXT NOT NULL,
                           amount REAL NOT NULL,
                           payment_date DATETIME DEFAULT CURRENT_TIMESTAMP,
                           mpesa_transaction_code TEXT,
                           status   TEXT DEFAULT 'CONFIRMED',
                           FOREIGN KEY(loan_id) REFERENCES loans(id))''')
            #Documents table 
            cursor.execute('''CREATE TABLE IF NOT EXISTS documens (
                           id TEXT PRIMARY KEY,
                           client_id TEXT NOT NULL.
                           document_type TEXT NOT NULL,
                           file_path TEXT NOT NULL,
                           uploaded_at DATETIME DEFAULT CURRENT_TIMESTAMP, 
                           FOREIGN KEY(client_id) REFERENCES CLIENTS(id))''')
            conn.commit()
    def generate_unique_id(self):
        return str(uuid.uuid4())
    def insert_loan_type(self, name, payment_frequency, interest_rate):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            loan_type_id = self.generate_unique_id()
            cursor.execute('''INSERT INTO loan_types 
                           (id, name, payment_frequency, interest_rate) VALUES (?,?,?,?)''',
                             (loan_type_id, name, payment_frequency, interest_rate))
            conn.commit()
            return loan_type_id
    def calculate_loan_details(self, principal, interst_rate, loan_type):
        '''calculate  loan details based on interest rate and principal'''
        total_amount = principal * (1 + (interst_rate / 100))
        return {
            'principal': principal,
            'tatal_amount': total_amount,
            'interset_amount' : total_amount - principal
        }
    def validate_file(self, filename):
        """validate uploaded file type"""
        allowed_extensions = { 'pdf', 'jpg','jpeg', 'png'}
        return filename.lower().split('.')[-1] in allowed_extensions
