from app.config.db import get_db
from werkzeug.security import generate_password_hash

class User:
    def __init__(self):
        self.db = get_db()
    
    
    def create_user(self, name, email, password):
        db = self.db
        db.execute(
                "INSERT INTO usuarios (nome, email, senha) VALUES (?, ?, ?)",
                (name, email, generate_password_hash(password))
            )
        db.commit()
    
    def edit_user(self, nome, email, id):
        db = self.db
        
        db.execute(
            'UPDATE usuarios SET nome = ?, email = ?'
            'WHERE id = ?',
            (nome, email, id,)
        )
        db.commit()
    
    def change_password(self, senha, id):
        db = self.db
        
        db.execute(
            'UPDATE usuarios SET senha = ?'
            'WHERE id = ?',
            (generate_password_hash(senha), id,)
        )
        db.commit()
    
    def delete_user(self, id):
        db = self.db
        db.execute('DELETE FROM usuarios WHERE id = ?', (id,))
        db.commit()
    
    def getUser_byEmail(self, email):
        db = self.db
        
        return db.execute(
            'SELECT * FROM usuarios WHERE email = ?', (email,)
        ).fetchone()
        
    
    def getUser_byID(self,id):
        db = self.db
        
        return db.execute(
            'SELECT * FROM usuarios WHERE id = ?', (id,)
        ).fetchone()
    