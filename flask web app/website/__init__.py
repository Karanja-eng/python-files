from flask import Flask

def create_app():
    app = Flask(__name__)   #__name__indicates the name of the app
    app.config['SECRET_KEY']= 'hjshjhdjah kjshkjdhjs'
    #you can type any string to create the secret key provided you dont share it with anyone
     #this will hide the cookies and secret data related to our website
    
    from .views import views
    from .auth import auth

    app.register_blueprint(views, url_prefix = '/')
    app.register_blueprint(auth, url_prefix = '/')
    return app