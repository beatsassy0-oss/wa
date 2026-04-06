import bcrypt
from flask import Flask, render_template, request, session, url_for, redirect, flash
from database.db import get_logs
import sqlite3
def get_db():
    db = sqlite3.connect('users.db')
    return db
app = Flask(__name__)
app.secret_key = 'wafisoursolution'
@app.route('/home')
@app.route('/')
def home():
    query = request.args.get('q')

    if query:
        query = query.lower()
        if 'home' in query:
            return redirect(url_for('home'))
        elif 'docs' in query:
            if session.get('username'):
               return redirect(url_for('docs'))
            else:
                flash("Please login to access documentation.")
                return redirect(url_for('login'))

        elif 'login' in query:
            return redirect(url_for('login'))
        elif 'dashboard' in query:
           return redirect(url_for('dashboard'))
    return render_template("hp.html")


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        dbs = get_db()

        cursor = dbs.cursor()
        data = cursor.execute(f'SELECT * FROM users WHERE username = "{username}"').fetchone()
        print(data)
        dbs.close()
        if data and bcrypt.checkpw(password.encode(), data[1].encode()):
            session['username'] = username
            flash('Login successful!')
            return redirect(url_for('home'))

        flash('Username or password incorrect')

    return render_template("login.html")


# if user in session ...
@app.route('/Support')
def support():
    return 'Support!'


@app.route('/about')
def about():
    return render_template("about.html")


@app.route('/docs', methods=['GET', 'POST'])
def docs():
    if 'username' in session:
        return render_template("docs.html")
    else:
        flash('login first!')
        return redirect(url_for('login'))


@app.route('/logout', methods=['GET', 'POST'])
def logout():
        session.clear()
        flash('Logout successful!')
        response=redirect(url_for('home'))
        response.delete_cookie(
            key=app.config.get('SESSION_COOKIE_NAME', 'session'),
            path=app.config.get('SESSION_COOKIE_PATH', '/'),
            domain=app.config.get('SESSION_COOKIE_DOMAIN', None),
            secure=app.config.get('SESSION_COOKIE_SECURE', False),
            httponly=app.config.get('SESSION_COOKIE_HTTPONLY', True),
            samesite=app.config.get('SESSION_COOKIE_SAMESITE', 'Lax'))
        return response

@app.route('/Dashboard')
def dashboard():
    print("SESSION:", session)
    if session.get('username') :
        logs = get_logs()
        if logs:
            return render_template("dashboard.html", logs=logs)
        else:
            flash("Login first!")
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True,port=5001)
