import os
import sqlite3
from flask import Flask, render_template, request, redirect, url_for, flash, session
from flask_login import LoginManager, Usermixin, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
from database import DatabaseManager
from mpesa_intergration import MpesaGateway
from sms_service import SMSService

app = Flask(__name__)
app.config['SECRET_KEY'] = os.urandom(24)
app.config['UPPLOAD_FOLDER'] = 'static/uploads'

#Database and servise Initializations
db_manager = DatabaseManager()
mpesa_gateway = MpesaGateway()
sms_service = SMSService()

#Login manager setup
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

class Admin(UserMixin):
    def __init__(self, id, username, password_hash):
        self.id = id
        self.username = username
        self.password_hash = password_hash

@login_manager.user_loader
def load_user(user_id):
    conn = db_manager.get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM admins WHWRE id = ?", (user_id,))
    user = cursor.fetchone()
    conn.close()

    if user:
        return Admin(user[0], user[1], user[2])
    return None

@app.route('/')
@login_required
def dashboard():
    conn = db_manager.get_connection()
    cursor = conn.cursor()

    #fetch key dashboard metrics
    cursor.execute("SELECT COUNT(*) FROM clients")
    total_clients = cursor.fetchone()[0]

    cursor.execute("SELECT SUM(principal_amount) FROM loans WHERE status = 'ACTIVE' ")
    total_active_loans = cursor.fetchone()[0] or 0

    cursor.execute ("SELECT COUNT(*) FROM loans WHERE status = 'DEFAULTED")
    defaulted_loans = cursor.fetchone()[0]

    conn.close()

    return render_template('dashboard.html',
                           total_clients = total_clients,
                           total_active_loans = total_active_loans,
                           defaulted_loans = defaulted_loans)

@app.route('/login', methods = ['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        conn = db_manager.get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM admins WHERE username = ?", (username,))
        admin = cursor.fetchone()
        conn.close()

        if admin and check_password_hash(admin[2], password):
            user = Admin(admin[0], admin[1], admin[2])
            login_user(user)
            return redirect(url_for('dashboard'))
        else:
            flash("invalid credentials error")
    return render_template('login.html')

@app.route('/create_client', method=['GET', 'POST'])
@login_required
def create_client():
    if request.method == 'POST':
        #clients details from form
        full_name = request.form['full_name']
        phone_number = request.form['phone_number']
        id_number = request.form['id_number']
        email = request.form['email', '']
        occupation = request.form.get('occupation', '')
        address = request.form.get('address', '')

        #profile picture appload
        profile_picture = request.files.get('profile_picture')
        if profile_picture:
            filename = secure_filename(profile_picture.filename)
            profile_pic_path = os.path.join(app.config['UPPLOAD_FOLDER'], 'profile_pictures', filename)
            profile_picture.save(profile_pic_path)
        else:
            profile_pic_path = None

        #Additional Documents upload
        documents = request.files.getlist('documents')
        uploaded_docs = []

        for doc in documents:
            if doc.filename != '':
                filename = secure_filename(doc.filename)
                doc_path = os.path.join(app.config['UPLOAD_FOLDER'], 'client_documents', filename)
                doc.save(doc_path)
                uploaded_docs.append(doc_path)
        
        #insert clients into database
        conn = db_manager.get_connection()
        cursor = conn.cursor()

        client_id = db_manager.generate_unique_id()

        cursor.execute(''' INSERT INTO clients (id, full_name,
                       phone_number, email, id_number, profile_picture, occupation, address) VALUES (?,?,?,?,?,?,?,?)''',
                       (client_id, full_name, phone_number, email, id_number, profile_pic_path, occupation, address))
        
        #insert documents
        for doc_path in uploaded_docs:
            doc_id = db_manager.generate_unique_id()
            cursor.execute(''' INSERT INTO documents(id, client id, document_type, file_path)
                            VALUES (?,?,?,?)''', 
                            (doc_id, client_id, 'MISC', doc_path))
            
            conn.commit()
            conn.close()

            flash('client created successfully!', 'success')
            return redirect(url_for('view_clients'))
    return render_template('create_client.html')

@app.route('/view_clients')
@login_required
def view_clients():
    conn = db_manager.get_connection()
    cursor = conn.cursor()

    cursor.execute('SELECT * FROM clients')
    clients = cursor. fetchall()
    conn.close()

    return render_template('view_clients.html', clients = clients)

@app.route('/client/<client_id>')
@login_required
def client_details(client_id):
    conn = db_manager.get_connection()
    cursor = conn. cursor()

    #Fetch client details
    cursor.execute("SELECT * FROM clients WHERE id = ?", (client_id,))
    client = cursor.fetchone()

    #fetch client loans
    cursor.execute('SELECT * FROM loans WHERE client_id = ?', (client_id,))
    loans = cursor.fetchall()

    #Fetch client payments
    cursor.execute("SELECT * FROM payments WHERE loan_id IN (SELECT id FROM loans WHWRE client_id = ?)", (client_id,))
    payments = cursor.fetchall()

    conn.close()

    return render_template('cient_details.html',
                           client = client,
                           loans = loans,
                           payments = payments)
@app.route('/loan_statistics')
@login_required
def loan_statistics():
    conn = db_manager.get_connection()
    cursor = conn.cursor()

    #Total amount disbursed
    cursor.execute('SELECT SUM (principal_amount) FROM loans')
    total_disbursed = cursor.fetchone()[0] or 0

    #Total outstadnning
    cursor.execute("SELECT SUM(total_amount - (SELECT COALESCE(SUM(amount), 0) FROM payments WHERE payments.loan_id = loans_id)) FROM loans WHERE status = 'ACTIVE'")
    total_outstanding = cursor.fetchone()[0] or 0

    #loans in arrears
    cursor.execute("SELECT COUNT(*) FROM loans WHERE status = 'DEFAULTED")
    loans_in_arrears = cursor.fetchone()[0]

    #Average Loan size 
    cursor.execute("SELECT AVG(principal_amount) FROM loans")
    average_loan_size = cursor.fetchone()[0] or 0

    conn.close()

    return render_template('statistics.html', 
                           total_disbursed= total_disbursed,
                           total_outstanding = total_outstanding,
                           loans_in_arrears = loans_in_arrears,
                           average_loan_size = average_loan_size)
@app.route('/disburse_loan', methods = ['POST'])
@login_required
def disburse_loan():
    client_id =request.form['client_id']
    principal_amount = float(request.form['principal_amount'])
    interest_rate = float(request.form['interest_rate'])
    loan_type_id = request.form['loan_type_id']

    #calculate loan details
    loan_details = db_manager.calculate_loan_details(principal_amount, interest_rate, loan_type_id)

    conn = db_manager.get_connection()
    cursor = conn.cursor()

    #Insert Loan
    loan_id = db_manager.generate_unique_id()
    cursor.execute('''INSERT INTO LOANS (
        id, client_id, loan_type_id, principal_amount, interest_rate) VALUES (?,?,?,?,?,?)''',
        (loan_id, client_details, loan_type_id, principal_amount,loan_details['total_amount'], interest_rate))
    conn.commit()

    #Get Client Phone for SMS
    cursor.execute("SELECT phone_number FROM clients WHERE id = ?", (client_id,))
    phone_number = cursor.fetchone()[0]

    conn.close()

    #Send sms Notification
    sms_service.send_loan_disbursment_alert(phone_number,{
        'prncipal': principal_amount,
        'interest_rate' : interest_rate,
        'first_payment_date' : 'Next month' #implement actual date logic
    })

    flash('Loan disbursed Succesfully', ' Success')
    return redirect(url_for('client_details', client_id=client_id))

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('login'))

@app.route('/reset_password', methods=['GET','POST'])
def reset_password():
    if request.method == 'POST':
        email = request.form['email']

        conn = db_manager.get_connection()
        cursor = conn.cursor()

        #Generate reset tolen
        reset_token = db_manager.generate_unique_id()

        cursor.execute('''
        UPDATE admins
        SET reset_token = ?,
        reset_token_expiry = datetime('now', '+1 hour') WHERE email = ?'''
        ,(reset_token, email))

        conn.commit()
        conn.close()

        #send reset email (Implement email sending logic)
        flash('password reset link sent toyour email', ' success')
        return redirect(url_for('login'))
    return render_template('reset_password.html')

if __name__ == '__main__':
    #Ensure uploaded directories exist
    os.mmakedirs(os.path.join(app.config['UPPLOA_FOLDER'], 'profile_pictures'), exist_ok = True)
    os.makedirs(os.path.join(app.config['UPPLOAD_FOLDER'], 'client_documents'), exist_ok=True)

    app.run(debug=True)