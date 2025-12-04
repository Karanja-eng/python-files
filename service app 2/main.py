import os
import sqlite3
import uuid
from datetime import datetime, timedelta 
from flask import Flask , render_template, request, redirect, url_for, session, flash
from flask_bcrypt import Bcrypt 
from werkzeug.utils import secure_filename
import requests # For MPESA api
import json

app =Flask(__name__)
app.secret_key = os.urandom(24)
bcrypt = Bcrypt(app)

#configuration
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE = os.path.join(BASE_DIR, 'services_platform.db')
UPLOAD_FOLDER = os.path.join(BASE_DIR, 'static', 'uploads')
ALLOWABLE_EXTENSIONS = {'png', 'jpg','jpeg','gif','pdf','mp4'}

#Ensure upload directory exists
def get_db_connection():
    """create database connection"""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """initalise the database with required tables"""
    with get_db_connection() as conn:
        conn.execute(''' 
                     CREATE TABLE IF NOT EXISTS user(
            id TEXT PRIMARY KEY,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT UNIQUE NOT NULL,
            user_type TEXT NOT NULL,
            acccount_type TEXT,
            registration_date DATETIME,
            last_login DATETIME)''')

        conn.execute( '''CREATE TABLE IF NOT EXISTS service_categories (
                     id TEXT PRIMARY KEY,
                     name TEXT UNIQUE NOT NULL,
                     parent_category TEXT,)''')
        conn.execute('''CREATE TABLE IF NOT EXISTS service_listings (
                     id TEXT PRIMARY KEY,
                     provider_id TEXT NOT NULL,
                     category_id TEXT NOT NULL,
                     title TEXT NOT NULL,
                     description TEXT,
                     price REAL NOT NULL,
                     location TEXT,
                     media_files TEXT,
                     created_at DATETIME,
                     FOREIGN KEY(provider_id) REFERENCES users(id),
                     FOREIGN KEY(category_id) REFERENCES service_categories(id))''')
        conn.execute('''CREATE TABLE IF NOT EXISTS bookings (
                     id TEXT NOT NULL,
                     service_id TEXT NOT NULL,
                     customer_id TEXTNOT NULL,
                     booking_date DATETIME,
                     status TEXT,
                     total_price REAL,
                     )''')
        conn.commit()
def generate_unique_id():
    """Generate a unique identifier"""
    return str(uuid.uuid4())

class MpesaAPI:
    """Daraja Mpesa integration"""
    def __init__(self,consumer_key,consumer_secret):
        self.consumer_key = consumer_key
        self.consumer_secret = consumer_secret
        self.access_token = self.get_access_token()

    def get_access_token(self):
        """Obtain Mpesa API access token"""
        #Implement Daraja access token retrieval logic
        pass
    def initiate_payment(self,phone_number,amount, services, service_id):
        """Initiate payment for a service"""
        #Implement Daraja Payment request logic
        pass
def allowed_file(filename):
    """Check if upploaded file is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWABLE_EXTENSIONS
    
@app.route('/register', methods =['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        user_type = request.form['user_type']

        #Hash password
        hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')

        #Generate unique ID
        user_id = generate_unique_id()

        try:
            with get_db_connection() as conn:
                conn.execute('''INSERT INTO users(
                             id, username, email, passwod, user_type, registration_date)
                             VALUES (?,?,?,?,?,?)''',
                             (user_id, username, email, hashed_password, user_type, datetime.now()))
                conn.commit()
            flash('Registraton successful!', 'success')
            return redirect(url_for('login'))
        except sqlite3.IntegrityError:
            flash('Username or email already exists', ' error')
    return render_template('register.html')
@app.route('/create_service_listing', methods =['GET','POST'])
def create_service_listing():
    if 'user_id' not in session or session.get('user_type') != 'service_provider':
        flash('You must be logged in as a service prvider', 'error')
        return redirect(url_for('login'))
    if request.method == 'POST':
            title = request.form['title']
            description = request.form['description']
            price = float(request.form['price'])
            category_id = request.form['category']

            #Handle file uploads
            media_files = []
            for file in request.files.getlist('media_files'):
                if file and allowed_file(file.filename):
                    filename = secure_filename(file.filename)
                    filepath = os.path.join(UPLOAD_FOLDER,filename)
                    file.save(filepath)
                    media_files.append(filename)
            service_id = generate_unique_id()
            with get_db_connection as conn:
                conn.execute('''
                INSERT INTO service_listings (
                id, provider_id, category_id, title, description, price, media_files, created_at)
                VALUES (?,?,?,?,?,?,?,?)''',
                (service_id, session['user_id'], category_id, title, description,price, json.dumps(media_files), datetime.now()))
                conn.commit()
            flash('Service listing created successfully!', 'success')
            return redirect(url_for('dashboard'))
    #Fetch categories for dropdown
    with get_db_connection() as conn:
        categories = conn.execute('SELECT * FROM service_categories').fetchall()
    return render_template('create_service_listing.html',categories = categories)

@app.route('/book_service/<service_id>', methods = ['POST'])
def book_servic(service_id):
    if 'usr_id' not in session or session.get('user_type') != 'customer':
        flash('You must be logged in as a customer', 'error')
        return redirect(url_for('login'))

    #Retrieve service details
    with get_db_connection as conn:
        service = conn.execute('SELECT * FROM service_listings WHERE id = ?',(service_id,)).fetchone()

    if not service:
        flash('Service not found', 'error')
        return redirect(url_for('services'))
    #calculate commisiion 
    total_price = service['price']
    commission = total_price * 0.03 #3% commission

    #Generate booking ID
    booking_id = generate_unique_id()

    #Initiate Mpesa payment
    mpesa_api =MpesaAPI(
        consumer_key= os.environ.get('MPESA_CONSUMER_KEY'),
        consumer_secret= os.environ.get('MPESA_CONSUMER_SECRET')
    )
    payment_response = mpesa_api.initiate_payment(
        phone_number= request.form['phone_number'],
        amount = total_price,
        service_id= service_id)

    if payment_response['status'] == 'success':
        with get_db_connection() as conn:
            conn.execute('''
            INSERT INTO bookings
            (id, service_id, customer_id, booking_date, status, total_price, commission_amount)
            VALUES (?,?,?,?,?,?,?,?)''',
            (booking_id, service_id, session['user_id'], datetime.now(),'paid', total_price,commission))
            conn.commit()
        flash('Service booked and paid successfully!', 'success')
    else:
        flash('payment failed. Please try again.','error')
    return redirect(url_for('dashboard'))

if __name__ == '__main__':
    init_db()
    app.run(debug=True)