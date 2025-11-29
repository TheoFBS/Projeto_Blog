import functools

from flask import (
    Blueprint, flash, g, redirect, render_template, request, session, url_for
)
from werkzeug.security import check_password_hash
from app.models.user import User

bp = Blueprint('auth', __name__, url_prefix='/auth')

@bp.route('/register', methods=('GET', 'POST'))
def register():
    if request.method == 'POST':
        name = request.form['username']
        email = request.form['email']
        password = request.form['password']
        error = None

        if not name:
            error = 'Username is required.'
        elif not email:
            error = 'Email is required.'
        elif not password:
            error = 'Password is required.'
        

        if error is None:
            try:
                user = User()
                user.create_user(name,email,password)
            except user.db.IntegrityError:
                error = f"{email} is already registered."
            else:
                return redirect(url_for("auth.login"))

        flash(error)

    return render_template('auth/register.html')


@bp.route('/login', methods=('GET', 'POST'))
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        user = User()
        user = user.getUser_byEmail(email)
        error = None

        if user is None:
            error = 'Incorrect username.'
        elif not check_password_hash(user['senha'], password):
            error = 'Incorrect password.'

        if error is None:
            session.clear()
            session['user_id'] = user['id']
            return redirect(url_for('index'))

        flash(error)

    return render_template('auth/login.html')


@bp.before_app_request
def load_logged_in_user():
    user_id = session.get('user_id')
    user_s = User()

    if user_id is None:
        g.user = None
    else:
        g.user = user_s.getUser_byID(user_id)


def login_required(view):
    @functools.wraps(view)
    def wrapped_view(**kwargs):
        if g.user is None:
            return redirect(url_for('auth.login'))

        return view(**kwargs)

    return wrapped_view

@bp.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))

@bp.route('/password', methods=('GET', 'POST'))
def password():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        user = User()
        user = user.getUser_byEmail(email)
        error = None
        
        if user is not None:
            new_password = User()
            new_password.change_password(password, user['id'])
            return logout()
        else:
            error = 'Email não cadastrado!'
            flash(error)
    return render_template('auth/password.html')