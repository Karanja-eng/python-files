from website import create_app
#importing the create app function created in website folder

app = create_app()

if __name__== '__main__':
#this line means that only if you run the main.py file will the app run
    
    app.run(debug=True)
    #this means that every time you make a change in yhe python code it will re run the app
