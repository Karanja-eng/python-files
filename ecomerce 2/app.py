from flask import Flask, render_template, request, redirect, url_for, flash, session
from werkzeug.utils import secure_filename
import os
import sqlite3 
from geopy.distance import geodesic #For distance calculation

app = Flask(__name__)
app.secret_key = 'my secret key'

UPPLOAD_FOLDER = 'uploads'
app.config['UPPLOAD_FOLDER'] = UPPLOAD_FOLDER
os.makedirs(UPPLOAD_FOLDER, exist_ok=True)

#initialize the database
def init_db():
    conn = sqlite3.connect('db.sqlite3')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS users(
              id INTEGER PRIMARY KEY AUTOINCREAMENT,
              username TEXT UNIQUE NOT NULL,
              password TEXT NOT NULL,
              latitude REAL NOT NULL,
              longitude REAL NOT NULL)''')
    c.execute('''CREATE TABLE IF NOT EXISTS services(
              id INTEGER PRIMARY KEY AUTOINCREAMENT,
              title TEXT NOT NULL,
              description  TEXT,
              file_path TEXT,
              user_id INTEGER,
              FOREIGN KEY (user_id) REFERENCES users(id))''')
    conn.commit()
    conn.close()
#init_db()

#registration route
@app.route('/register', methods=['GET','POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        lattitude = float(request.form('lattitude'))
        longitude = float(request.form['longitude'])
        conn = sqlite3.connect('db.sqlite3')
        c = conn.cursor()
        try:
            c.execute('INSERT INTO users (username , password, latitude , longitude) VALUES (?,?,?,?)',
                      (username, password, lattitude, longitude))
            conn.commit()
            flash('registration successful. Please log in.', 'success')
            return redirect(url_for('login'))
        except sqlite3.IntegrityError:
            flash("Username already exists ", 'error')
        finally:
            conn.close()
    return render_template('register.html')

#Login route
@app.route('/Login',methods=['GET','POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        conn = sqlite3.connect('db.sqlite3')
        c = conn.cursor()
        c.execute('SELECT * FROM users WHERE username = ? AND password = ?', 
                  (username,password))
        user = c.fetchone()
        conn.close()
        if user:
            session['user_id'] = user[0]
            session['username'] = user[1]
            return redirect(url_for('dashboard'))
        flash('Invalid credentials.', 'error')
    return render_template('login.html')
#Dashboard route
@app.route('/dashboard', methods=['GET','POST'])
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    if request.method == 'POST':
        title = request.form['title']
        description = request.form['description']
        file = request.files['file']
        if file:
            filename = secure_filename(file.filename)
            file_path = os.path.join(app.config['UPPLOAD_FOLDER'], filename)
            file.save(file_path)
            conn = sqlite3.connect('db.sqlite3')
            c =  conn.cursor()
            c.execute('INSERT INTO services (title, description, file_path, user_id) VALUES (?,?,?,?)',
                      (title, description, file_path, session['user_id']))
            conn.commit()
            conn.close()
            flash('Service posted succesfully.', 'success')
    conn.sqlite3.connect('db.sqlite3')
    c = conn.cursor()
    c.execute('SELECT * FROM services WHERE user_id = ?', (session['user_id'],))
    services = c.fetchall()
    conn.close()
    return render_template('dashboard.html', services = services)
#search nearby services
@app.route('/search', methods=['GET','POST'])
def search():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    results = []
    if request.method == 'post':
        radius = float(request.form['radius'])
        conn = sqlite3.connect('db.sqlite3')
        c = conn.cursor()
        c.execute('SELECT latitude, longitude FROM users WHERE id = ?', (session['user_id'],))
        user_location = c.fetchone()
        if user_location:
            c.execute('SELECT u.username, s.title, s.description, s.file_path,u.latitude, u.longitude FROM services s JOIN users u ON s.user_id = u.id')
            all_services = c.fetchall()
            for service in all_services:
                service_location = (service[4], service[5])
                distance = geodesic(user_location, service_location).kilometers
                if distance <= radius:
                    results.append({
                        'username': service[0],
                        'title': service[1],
                        'description': service[2],
                        'file_path': service[3],
                        'distance': round(distance, 2)
                    })
        conn.close()
    return render_template('search.html', results = results)

if __name__ == '__main__':
    app.run(debug=True)