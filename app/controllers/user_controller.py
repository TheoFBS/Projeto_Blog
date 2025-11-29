from flask import (
    Blueprint, flash, g, redirect, render_template, request, url_for
)
from werkzeug.exceptions import abort

from .auth import login_required
from app.models.post import Post
from app.models.user import User
from app.models.like import Like

bp = Blueprint('user', __name__, url_prefix='/user')

@bp.route('/perfil/<int:id>/', methods=('GET', 'POST'))
@login_required
def perfil(id):
    posts = Post()
    posts = posts.getPost_byUser(id)
    return render_template('user/perfil.html', posts=posts)

@bp.route('/<int:id>/edit', methods=('GET', 'POST'))
@login_required
def edit(id, check_author=True):
    user = User()    
    if request.method == 'POST':
        nome = request.form['nome']
        email = request.form['email']
        error = None
        
        if user.getUser_byEmail(email) is not None:
            error = 'Email já cadastrado'
            flash(error)
        else:
            edit_user = User()
            edit_user = edit_user.edit_user(nome,email,id)
            return redirect(url_for('auth.login'))
    user.getUser_byID(id)
    return render_template('user/edit.html', user=user)


@bp.route('/<int:id>/delete', methods=('POST',))
@login_required
def delete(id):
    delete_user = User()
    delete_user = delete_user.delete_user(id)
    return redirect(url_for('blog.index'))
