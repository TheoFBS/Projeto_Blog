from flask import (
    Blueprint, flash, g, redirect, render_template, request, url_for
)
from werkzeug.exceptions import abort

from .auth import login_required
from app.models.post import Post
from app.models.like import Like

bp = Blueprint('blog', __name__)


@bp.route('/')
def index():
    posts = Post()
    posts = posts.getAll_Posts()
    
    return render_template('blog/index.html', posts=posts)


@bp.route('/create', methods=('GET', 'POST'))
@login_required
def create():
    if request.method == 'POST':
        title = request.form['titulo']
        body = request.form['corpo']
        error = None

        if not title:
            error = 'É necessário um Título.'

        if error is not None:
            flash(error)
        else:
            new_post = Post()
            new_post = new_post.criar(title, body, g.user['id'])
            return redirect(url_for('blog.index'))

    return render_template('blog/create.html')


@bp.route('/<int:id>/update', methods=('GET', 'POST'))
@login_required
def update(id, check_author=True):
    post = Post()
    
    post = post.getPost_byID(id)
    if post is None:
        abort(404, f"Post id {id} doesn't exist.")
    if check_author and post['usuario_id'] != g.user['id']:
        abort(403)

    if request.method == 'POST':
        title = request.form['titulo']
        body = request.form['corpo']
        error = None

        if not title:
            error = 'É necessário um Título.'

        if error is not None:
            flash(error)
        else:
            edit_post = Post()
            edit_post = edit_post.editar(title, body, id)
            return redirect(url_for('blog.index'))

    return render_template('blog/update.html', post=post)


@bp.route('/<int:id>/delete', methods=('POST',))
@login_required
def delete(id):
    delete_post = Post()
    delete_post = delete_post.deletar(id)
    return redirect(url_for('blog.index'))


@bp.route('/like/<int:idPost>/<int:idUser>/', methods=('POST','GET',))
@login_required
def like(idPost, idUser):
    if g.user['id'] != idUser:
        abort(403)
    
    like = Like()
    if like.getCurtida(idPost, idUser) == None:
        like.criar(idPost,idUser)
    else:
        like.deletar(idPost,idUser)
    return redirect(url_for('blog.index'))


@bp.app_context_processor
def utility_processor():
    def check_user_liked(post_id):
        if g.user:
            like = Like()
            return like.getCurtida(post_id, g.user['id']) is not None
        return False
    
    def count_likes(post_id):
        like = Like()
        return like.countlikes(post_id)
    
    return dict(check_user_liked=check_user_liked, count_likes=count_likes)

@bp.route('/search', methods=('GET', 'POST'))
def search():
    if request.method == 'POST':
        busca = request.form['busca']
        modo = request.form['modo']
        error = None

        if not modo:
            error = 'É necessário escolher onde ira buscar!'

        if error is not None:
            flash(error)
        else:
            search_post = Post()
            if modo == 'titulo':
                search_post = search_post.search_postTitle(busca)
            else:
                search_post = search_post.search_postBody(busca)

    return render_template('blog/search.html', search_posts = search_post, busca = busca)