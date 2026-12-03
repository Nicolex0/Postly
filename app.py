from flask import Flask, render_template, redirect, url_for, request, flash
from models import db, User, Post, Like
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash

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

# Route to home page with posts in order of date created
@app.route('/')
def home():
    posts = Post.query.order_by(Post.date_created.desc()).all()
    return render_template('home.html', posts=posts)

# Route to create a new user account
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        bio = request.form.get('bio', '')

        # Add filter to check if username already taken
        if User.query.filter_by(username=username).first():
            flash('Username already taken')
            return redirect(url_for('register'))

        # Add filter to check if account with email already exists
        if User.query.filter_by(email=email).first():
            flash('Email already linked to an account')
            return redirect(url_for('login'))

        hashed = generate_password_hash(password)
        new_user = User(username=username, email=email, password=password, bio=bio)
        db.session.add(new_user)
        db.session.commit()
        flash('Account created! Login to continue')
        return redirect(url_for('login'))
    return render_template('register.html')

# Route to login to an existing account
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        user = User.query.filter_by(username=username).first()
        if user and check_password_hash(user.password, password):
            login_user(user)
            return redirect(url_for('home'))
        flash('Wrong username or password')
    return render_template('login.html')

# Route to log out of account
@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('home'))

with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(debug=True)



# Create tables
# with app.app_context():
#     db.create_all()
#     print("Database created!")

# if __name__ == '__main__':
#     app.run(debug=True)