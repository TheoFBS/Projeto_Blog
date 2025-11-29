Link para o repositório:
https://github.com/TheoFBS/Projeto_Blog

-- -----------------------------------------------------
SOBRE O DESENVOLVIMENTO
-- -----------------------------------------------------
Não foquei na parte de desing do site, mesmo por que sou horrivel nela, mas sim em entregar o modelo MVC com todas funções requisitadas funcionando. Agora as funções estão funcionando, embora por serem simples são facilmente quebradas, os Templates(Views) e os Models não se comunicam entre si, ambos se comunicam com os Controllers, que funciona como intermediário. Os controllers não acessam o banco, sendo função dos models.
-- -----------------------------------------------------

-- -----------------------------------------------------
Iniciar o banco de dados 
    (Por ser uma instancia, os dados são apagados se ele for reiniciado)
$ flask --app app init-db

Iniciar o app
$ flask --app app run --debug 
-- -----------------------------------------------------

-- -----------------------------------------------------
-- FUNÇÕES GET
-- -----------------------------------------------------
-- getUser_byEmail {realizar a procura de usuário por email e retornar o id de usuário ou os dados de usuário}
-- getUser_byID {realizar a procura de usuário por ID e retornar os dados de usuário}
-- -----------------------------------------------------
-- getPost_byID {realizar a procura por uma postagem específica (postid) e retornar os dados desta postagem}
-- getPost_byUser {buscar todas as postagens realizadas por um usuário e retornar os dados da postagem}
-- -----------------------------------------------------
-- search_postBody {realizar uma busca por similaridade da string com o 'corpo' das postagens // retornar as postagens que se enquadrem}
-- search_postTitle {realizar uma busca por similaridade da string com o 'título' das postagens // retornar as postagens que se enquadrem}
-- -----------------------------------------------------
-- getPostsLikedByUser {procurar as postagens curtidas pelo usuário}
-- countlikes {buscar e contar os likes de uma determinada postagem, retornar a contagem}
-- -----------------------------------------------------

-- -----------------------------------------------------
-- FUNÇÕES DE BD
-- -----------------------------------------------------
-- user.py
-- -----------------------------------------------------
-- create_user {Insere os dados de usuário no banco criando um novo usuário}
-- edit_user {atualiza informações do usuário}
-- delete_user{apagar um usuário do banco}
-- -----------------------------------------------------
-- post.py
-- -----------------------------------------------------
-- criar {Insere os dados de um post no banco criando um novo post}
-- editar {atualiza os dados de um post}
-- deletar {apagar um post do banco}
-- -----------------------------------------------------
-- like.py
-- -----------------------------------------------------
-- getCurtida, criar, deletar { Funções para se não houver um like adiciona, se houver o like remove (toggle) // a existência de like é manejada no programa. }
-- -----------------------------------------------------