from flask import Flask, render_template, redirect, url_for, request, session, flash
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
import os

app = Flask(__name__)
app.secret_key = os.urandom(24).hex()


login_manager = LoginManager(app)
login_manager.login_view = 'login'
login_manager.login_message = "Для доступа к секретной странице необходимо авторизоваться."

# Данные пользователя
USER_DATA = {"user": "qwerty"}


class User(UserMixin):
    def __init__(self, id):
        self.id = id


@login_manager.user_loader
def load_user(user_id):
    return User(user_id) if user_id in USER_DATA else None


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/visits/')
def visits():

    session['visits'] = session.get('visits', 0) + 1
    return render_template('visits.html', count=session['visits'])


@app.route('/login/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        if request.form.get('remember'):
            remember = True
        else:
            remember = False

        if username in USER_DATA and USER_DATA[username] == password:
            login_user(User(username), remember=remember)
            flash('Успешный вход!', 'success')
            return redirect(request.args.get('next') or url_for('index'))

        flash('Неверно введённые данные.', 'error')
    return render_template('login.html')


@app.route('/logout/')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))


@app.route('/secret/')
@login_required
def secret():
    return render_template('secret.html')


if __name__ == '__main__':
    app.run(debug=True)