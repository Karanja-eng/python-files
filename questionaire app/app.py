from flask import Flask, render_template, request, redirect, url_for
import pandas as pd
import os

app = Flask(__name__)

#Ensure the data directory exists 
data_dir = 'data/'

if not os.path.exists(data_dir):
    os.makedirs(data_dir)

#Define the path for the excell file
excel_file_path = os.path.join(data_dir, 'responses.xlsx')

#Create an excell file if it does not exist
if not os.path.isfile(excel_file_path):
    df = pd.DataFrame(columns =['Nmae', 'Email', 'Location', 'Coordinates'])
    df.to_excel(excel_file_path, index = False)

@app.route('/', methods = ['GET', 'POST'])
def index():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        location = request.form.get('location')
        coordinates = request.form.get('coordinates')

        #Create a data Frame and append the new record
        df = pd.read_excel(excel_file_path)
        df = df.append({'Name': name,
                        'Email':email,
                        'Location': location,
                        'Coordinates': coordinates},
                          ignore_index = True)
        #save the apploaded data frame to excel
        df.to_excel(excel_file_path,index=False)

        return render_template('result.html', name = name)
    return render_template('index.html')