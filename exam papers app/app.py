from flask import Flask, request, render_template,redirect, url_for
import os

app = Flask(__name__)

#Set the upload folder directory
UPLOAD_FOLDER = 'uploads/'
app.config['UPPLOAD_FOLDER'] = UPLOAD_FOLDER

#Ensure the uploads directory exists
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

@app.route('/')
def index():
    #List files in the upload directory
    files = os.listdir(app.config['UPPLOAD_FOLDER'])
    return render_template('index.html', files = files)

@app.route('/upload', methods = ['GET', 'POST'])
def upload_file():
    if request.method == 'POST':
        file = request.files['file']
        if file:
            file.save(os.path.join(app.config['UPPLOAD_FOLDER'], file.filename))
            return redirect(url_for('index'))
    return render_template('uppload.html')

if __name__ == '__main__':
    app.run(debug= True)