Sistema de Estoque com SQLite (Python CLI)

Um sistema de gerenciamento de estoque desenvolvido em Python, utilizando SQLite como banco de dados local.
O projeto implementa um CRUD completo (Create, Read, Update, Delete) através de um menu interativo no terminal.

Tecnologias utilizadas:

. Python 3

. SQLite

. Interface via terminal (CLI)

. Git para versionamento

Funcionalidades:

. Adicionar produto

. Listar estoque

. Editar produto (nome, preço ou quantidade)

. Remover produto

. Validação básica de entradas

. Persistência de dados com SQLite

Estrutura do Projeto:

sistema-estoque-sqlite/

│├── main.py

├── .gitignore

└── README.md

Como executar o projeto:

1- Clone o repositório: git clone https://github.com/kochemlorenzo/sistema-estoque-sqlite.git

2- Entre na pasta do projeto: cd sistema-estoque-sqlite

3- Execute o programa: python main.py

Como funciona,
ao iniciar o programa, um menu interativo será exibido:

1 - Adicionar item

2 - Remover produto

3 - Listar estoque

4 - Editar estoque

5 - Sair

Os dados são armazenados em um banco SQLite local (banco.db), que é criado automaticamente na primeira execução.

Conceitos aplicados:

. Manipulação de banco de dados com sqlite3

. Estruturação de funções

. Laço de repetição (while True)

. Validação de entrada de dados

. Boas práticas com .gitignore

. Versionamento com Git
