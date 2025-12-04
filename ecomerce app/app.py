from flask import Flask, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3

app = Flask(__name__)
app.secret_key = 'your_secret_key'

#Database setup
def init_db():
    conn = sqlite3.connect('ecommerce.db')
    c = conn.cursor()
    #users table
    c.execute(''' CREATE TABLE IF NOT EXISTS users (
              id INTEGER PRIMARY KEY AUTOINCREMENT,
              username TEXT UNIQUE NOT NULL,
              email TEXT UNIQUE NOT NULL,
              password TEXT NOT NULL
              )''')
    #products table
    c.execute('''CREATE TABLE IF NOT EXISTS products (
              id INTEGER PRIMARY KEY AUTOINCREMENT,
              title TEXT NOT NULL,
              description TEXT,
              price REAL NOT NULL,
              user_id INTEGER,
              FOREIGN KEY (user_id) REFERENCES users(id)
              ) ''')
    conn.commit()
    conn.close()
init_db()
#Routes
@app.route('/')
def home():
    conn = sqlite3.connect('ecommerce.db')
    c = conn.cursor()
    c.execute('SELECT * FROM products')
    products = c.fetchall()
    conn.close()
    return render_template('index.html', products = products)

@app.route('/login', methods = ['GET','POST'])
def login():
    if request.method == 'POST':
        email= request.form['email']
        password = request.form['password']
        conn = sqlite3.connect('ecommerce.db')
        c = conn.cursor()
        c.execute('SELECT * FROM users WHERE email = ?', (email,))
        user = c.fetchone()
        conn.close()
        if user and check_password_hash(user[3], password):
            session['user_id'] = user[0]
            session['username'] = user[1]
            flash('Logged in successfully!!')
            return redirect(url_for('home'))
        else:
            flash('Login failed. Check your email and password.')
    return render_template('login.html')
@app.route('/signup', methods = ['GET','POST'])
def signup():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        hashed_password = generate_password_hash(password, method = 'sha256')

        try:
            conn = sqlite3.connect('ecomerce.db')
            c = conn.cursor()
            c.execute('INSERT INTO users (username, email, password) VALUES (?, ?, ?)',
                      (username, email, hashed_password))
            conn.commit()
            conn.close()
            flash('Account created succesfully! Please log in.')
            return redirect(url_for('login'))
        except sqlite3.IntegrityError:
            flash('Username or email already exists. Please try again.')
    return render_template('signup.html')

@app.route('/logout')
def logout():
   session.pop('user_id', None)
   session.pop('username', None)
   flash('Logged out successfully!')
   return redirect(url_for('home'))

@app.route('/post_item', methods =['GET', 'POST'])
def post_item():
    if 'user_id' not in session:
        flash('you must be logged in to post an item.')
        return redirect(url_for('login'))
    
    if request.method == 'POST':
        title = request .form['title']
        description = request.form['description']
        price = float(request.form['price'])
        user_id = session['user_id']

        conn = sqlite3.connect('ecommerce.db')
        c = conn.cursor()
        c.execute('INSERT INTO products (title, desription, price , user_id) VALUES (?, ?, ?,?) ',
                   (title, description, price, user_id))
        conn.commit()
        conn.close()
        flash('Item posted succesfully!')
        return redirect(url_for('home'))
    return render_template('post_item.html')
if __name__ =='__main__':
    app.run(debug = True)