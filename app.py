#im going to build to buld a flask app which register user
#and saves its data to an data base then later we can see 
#all datas and modify it
from flask import Flask, render_template, flash, redirect, url_for, request, session
from flask_sqlalchemy import SQLAlchemy
from form import Form
from werkzeug.security import check_password_hash, generate_password_hash
import os

#Creating an flask app object
app = Flask(__name__)

app.secret_key = os.environ.get("SECRET_KEY", "devkey")
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.sqlite3'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Users(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    name = db.Column(db.String(100), unique=True)
    password = db.Column(db.String(200))

    def __init__(self, name, password):
        self.name = name
        self.password = password

@app.route("/", methods=['GET', 'POST'])
def register():
    form = Form()
    if form.validate_on_submit():
        name = form.name.data
        hashed_password = generate_password_hash(form.password.data)

        existing_user = Users.query.filter_by(name=name).first()
        if existing_user:
            flash("username already taken")
            return render_template('form.html', form = form)

        user = Users(name=name, password=hashed_password)
        db.session.add(user)
        db.session.commit()
        return "user added"
    return render_template('form.html', form = form)

@app.route("/login", methods = ['GET', 'POST'])
def login():
    if request.method == 'POST':
        name = request.form['name']
        password = request.form['password']

        user = Users.query.filter_by(name=name).first()
        if user and check_password_hash(user.password, password):
            session['user_id'] = user.id
            return redirect(url_for('loginsuccessful'))
        else:
            flash("Invalid credentials")
    
    return render_template('login.html')

#view all users
@app.route("/alluser")
def allusers():
    all_users = Users.query.all()
    return render_template('alluser.html', users = all_users)

@app.route("/deleteuser/<int:id>", methods = ['POST'])
def delete(id):
    if 'user_id' not in session:
        return redirect(url_for('login'))
    user = Users.query.get(id)

    if user:
        db.session.delete(user)
        db.session.commit()
    return redirect(url_for('allusers'))

@app.route("/updateuser/<int:id>", methods = ['GET', 'POST'])
def update(id):
    if 'user_id' not in session:
        return redirect(url_for('login'))
    user = Users.query.get(id)

    if not user:
        return redirect(url_for('allusers'))

    if request.method == 'POST':
        new_name = request.form['name']
        user.name = new_name
        db.session.commit()
        return redirect(url_for('allusers'))
    
    return render_template('update.html', user=user)

@app.route('/loginsuccessful')
def loginsuccessful():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return render_template('loginsuccessful.html')

@app.route("/logout", methods = ['POST'])
def logout():
    session.pop('user_id', None)
    return redirect(url_for('login'))

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
        