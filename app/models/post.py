from app.config.db import get_db

class Post:
    def __init__(self):
        self.db = get_db()
    
    
    def getAll_Posts(self):
        db = self.db
        
        all_posts = db.execute(
            'SELECT p.id, p.titulo, p.corpo, p.data_criacao, p.usuario_id, u.nome ' 
            'FROM postagens p JOIN usuarios u ON p.usuario_id = u.id '
            'ORDER BY p.data_criacao DESC'
        ).fetchall()
        
        return all_posts
    
    
    def criar(self, title, body, user_id):
        db = self.db
        db.execute(
                "INSERT INTO postagens (titulo, corpo, usuario_id) VALUES (?, ?, ?)",
                (title, body, user_id,)
            )
        db.commit()
    
    
    def editar(self, title, body, id):
        db = self.db
        db.execute(
            'UPDATE postagens SET titulo = ?, corpo = ?'
            ' WHERE id = ?',
            (title, body, id,)
        )
        db.commit()
    
    def deletar(self, id):
        self.getPost_byID(id)
        db = self.db
        db.execute('DELETE FROM postagens WHERE id = ?', (id,))
        db.commit()
    
    def getPost_byID(self, id, check_author=True):
        post = get_db().execute(
        'SELECT p.id, p.titulo, p.corpo, p.data_criacao, p.usuario_id, u.nome'
        ' FROM postagens p JOIN usuarios u ON p.usuario_id = u.id'
        ' WHERE p.id = ?',
        (id,)
        ).fetchone()

        return post
    
    def getPost_byUser(self, idUser):
        db = self.db
        
        user_posts = db.execute(
            'SELECT p.id, p.titulo, p.corpo, p.data_criacao, p.usuario_id, u.nome ' 
            'FROM postagens p JOIN usuarios u ON p.usuario_id = u.id '
            'WHERE p.usuario_id = ?'
            'ORDER BY p.data_criacao DESC',
            (idUser,)
        ).fetchall()
        
        return user_posts
    
    def search_postTitle(self, search_title):
        db = self.db
        
        search_posts = db.execute(
            'SELECT p.id, p.titulo, p.corpo, p.data_criacao, p.usuario_id, u.nome '
            'FROM postagens p JOIN usuarios u ON p.usuario_id = u.id '
            'WHERE p.titulo LIKE ? '
            'ORDER BY p.data_criacao DESC', 
            (f'%{search_title}%',)
        ).fetchall()
        
        return search_posts
    
    def search_postBody(self, search_body):
        db = self.db
        
        search_posts = db.execute(
            'SELECT p.id, p.titulo, p.corpo, p.data_criacao, p.usuario_id, u.nome '
            'FROM postagens p JOIN usuarios u ON p.usuario_id = u.id '
            'WHERE p.corpo LIKE ? '
            'ORDER BY p.data_criacao DESC', 
            (f'%{search_body}%',)
        ).fetchall()
        
        return search_posts