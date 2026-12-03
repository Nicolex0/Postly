from flask import Flask, render_template, redirect, url_for, request, flash
from models import db, User, Post, Like
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_has, check_password_hash

app = Flask(__name__)
app.config['SECRET_KEY'] = 'levels-secret-key'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///levels.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
login_manager = LoginManager(app)
login_manager.login_view = 'login'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

@app.route('/')
def home():
    posts = Post.query.order_by(Post.date_created.desc()).all()
    return render_template('home.html', posts=posts)

# Create tables
# with app.app_context():
#     db.create_all()
#     print("Database created!")

# if __name__ == '__main__':
#     app.run(debug=True)