from flask import Flask
app = Flask(__name__, template_folder='../templates')

#to genereate a secret key: 
'''import secrets 
secrets.token_hex(16)'''

app.config['SECRET_KEY'] ='f92c90971458ab4cf2ac2ce95aac3baf' 

app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///site.db'

from flask_sqlalchemy import SQLAlchemy
db=SQLAlchemy(app)

from flask_login import LoginManager
login_manager =LoginManager(app)

#login
from flask_login import LoginManager
from app.models import User
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"

@login_manager.user_loader
def load_user(user_id):  #flask passes stored ID
    return User.query.get(int(user_id))


#for hash password

from flask_bcrypt import Bcrypt

bcrypt = Bcrypt(app)
from app import routes