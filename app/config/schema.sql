-- schema.sql

-- Apaga as tabelas se elas já existirem, para permitir uma reinicialização limpa do banco.
DROP TABLE IF EXISTS usuarios;
DROP TABLE IF EXISTS postagens;
DROP TABLE IF EXISTS likes;

-- Cria a tabela de usuários
CREATE TABLE usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    senha VARCHAR(255) NOT NULL,
    data_criacao TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- Cria a tabela de postagens
CREATE TABLE postagens (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    usuario_id INTEGER NOT NULL,
    titulo VARCHAR(255) NOT NULL,
    corpo TEXT NOT NULL,
    data_criacao TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    -- Define a chave estrangeira que liga uma postagem a um usuário.
    -- Se um usuário for deletado, todas as suas postagens também serão (ON DELETE CASCADE).
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id) ON DELETE CASCADE
);

-- Cria a tabela de likes
CREATE TABLE likes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    usuario_id INTEGER NOT NULL,
    postagem_id INTEGER NOT NULL,
    -- Define a chave estrangeira que liga um like a um usuário e a uma postagem.
    -- Se um usuário ou postagem for deletado, todos os likes também serão (ON DELETE CASCADE).
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id) ON DELETE CASCADE
    FOREIGN KEY (postagem_id) REFERENCES postagem(id) ON DELETE CASCADE
);