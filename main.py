import sqlite3

conexao = sqlite3.connect("banco.db")
cursor = conexao.cursor()

cursor.execute("""CREATE TABLE IF NOT EXISTS estoque(
               id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
               produto TEXT NOT NULL,
               preco FLOAT NOT NULL,
               quantidade INT NOT NULL
               )""")

def menu():
    print("1-Adicionar item")
    print("2-Remover produto")
    print("3-Listar estoque")
    print("4-Editar estoque")
    print("5-Sair")

def adicionar_produto():
    produto = input('Digite o nome do seu produto: ').strip().lower()
    try:
        preco = float(input('Digite o valor do produto R$ '))
        quantidade = int(input('Digite a quantidade do produto: '))

        cursor.execute("""INSERT INTO estoque
               (produto, preco, quantidade)VALUES(?, ?, ?)""",
               (produto, preco, quantidade))
        conexao.commit()
        print("Produto adicionado com sucesso!")
    except ValueError:
        print('Entrada de dados inválida!')
        return
    
def remover_produto():
    listar_estoque()
    id_remover = input('Qual id voce deseja remover? ').strip()

    if id_remover.isdigit():
        cursor.execute("DELETE FROM estoque WHERE id = ?", (id_remover,))
        conexao.commit()
        print(f"Produto com ID {id_remover} removido com sucesso!")
    else:
        print("Erro: Por favor, digite apenas o número do ID.")


def listar_estoque():
    cursor.execute("""SELECT * FROM estoque""")
    armazenamento = cursor.fetchall()

    for item in armazenamento:
        id, produto, preco, quantidade = item
        print(f"""Id: {id}
        Preco:{preco}
        Produto:{produto}
        Quantidade:{quantidade}""")
        print("\n")

def editar_estoque():
    listar_estoque()
    id_editar = input('Qual id voce deseja editar? ').strip()

    if id_editar.isdigit():
        alterar = input('O que voce deseja alterar: Produto, Preço ou Quantidade: ').strip().lower()
        if alterar == 'produto':
            coluna = 'produto'
        elif alterar == 'preco' or alterar == 'preço':
            coluna = 'preco'
        elif alterar == 'quantidade':
            coluna = 'quantidade'
        else:
            print('Opção inválida!')
            return
        
        novo_valor = input(f'Digite o novo valor para {alterar}: ').strip()
        cursor.execute(f"UPDATE estoque SET {coluna} = ? WHERE id = ?", (novo_valor, id_editar))
        conexao.commit()
        print("Produto atualizado com sucesso!")
    else:
        print('Entrada inválida! Digite um ID numérico.')

while True:
    menu()
    opcao = input('Escolha uma opção: ')
    
    if opcao == '1':
        adicionar_produto()
    elif opcao == '2':
        remover_produto()
    elif opcao == '3':
        listar_estoque()
    elif opcao == '4':
        editar_estoque()
    elif opcao == '5':
        break
    else:
        print('Entrada inválida! Escolha uma opção existente')
    