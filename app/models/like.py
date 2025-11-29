from app.config.db import get_db

class Like:
    def __init__(self):
        self.db = get_db()
    
    def getCurtida(self, idPost, idUser):
        db = self.db
        
        like = db.execute(
            'SELECT * FROM likes WHERE usuario_id = ? AND postagem_id = ?',
            (idUser, idPost,)
        ).fetchone()
        
        return like
    
    def criar(self, idPost, idUser):
        db = self.db
        db.execute(
            "INSERT INTO likes (usuario_id, postagem_id) VALUES (?, ?)",
            (idUser, idPost,)
        )
        db.commit()
    
    def deletar(self, idPost, idUser):
        db = self.db
        db.execute(
            'DELETE FROM likes WHERE usuario_id = ? AND postagem_id = ?',
            (idUser, idPost,)
            )
        db.commit()
    
    def countlikes(self, idPost):
        db = self.db
        total = db.execute(
            'SELECT COUNT(*) AS total FROM likes WHERE postagem_id = ?',
            (idPost,)
        ).fetchone()
        
        return int(total['total'])
    
    def getPostsLikedByUser(self, idUser):
        db = self.db
        
        liked_posts = db.execute(
            'SELECT u.nome, p.*'
            'FROM likes l JOIN postagens p ON p.id = l.postagem_id'
            'LEFT JOIN usuarios u ON p.usuario_id = u.id'
            'WHERE l.usuario_id = ?'
            'ORDER BY p.data_criacao DESC',
            (idUser,)
        ).fetchall()
        
        return liked_posts