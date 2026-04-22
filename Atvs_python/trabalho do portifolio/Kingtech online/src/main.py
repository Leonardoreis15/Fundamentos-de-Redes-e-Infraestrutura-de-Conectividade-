from pathlib import Path
from produto import Produto
from cliente import Cliente
from vendedor import Vendedor
from venda import Venda

produtos = []
vendas = []
clientes = []
vendedores = []

SCRIPT_DIR = Path(__file__).resolve().parent
DADOS_DIR = SCRIPT_DIR / "dados"
PRODUTOS_TXT = DADOS_DIR / "produtos.txt"
CLIENTES_TXT = DADOS_DIR / "clientes.txt"
VENDEDORES_TXT = DADOS_DIR / "vendedores.txt"

def carregar_dados():
    try:
        with open(PRODUTOS_TXT, "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                id_produto, nome, preco = linha.strip().split(";")
                produtos.append(Produto(id_produto, nome, float(preco)))
    except FileNotFoundError:
        print("Arquivo de produtos não encontrado. Criando pasta 'dados' se necessário.")
        DADOS_DIR.mkdir(exist_ok=True)
    except Exception as e:
        print(f"Erro ao carregar produtos: {e}")

    try:
        with open(CLIENTES_TXT, "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                id_cliente, nome, cpf, email = linha.strip().split(";")
                clientes.append(Cliente(id_cliente, nome, cpf, email))
    except FileNotFoundError:
        print("Arquivo de clientes não encontrado.")
    except Exception as e:
        print(f"Erro ao carregar clientes: {e}")

    try:
        with open(VENDEDORES_TXT, "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                id_vendedor, matricula, nome, cpf, email = linha.strip().split(";")
                vendedores.append(Vendedor(id_vendedor, matricula, nome, cpf, email))
    except FileNotFoundError:
        print("Arquivo de vendedores não encontrado.")
    except Exception as e:
        print(f"Erro ao carregar vendedores: {e}")


def menu():
    while True:
        print("\n=== MENU PRINCIPAL ===")
        print("1 - Cadastrar Produto")
        print("2 - Cadastrar Cliente")
        print("3 - Cadastrar Vendedor")
        print("4 - Listar Produtos")
        print("5 - Registrar Venda")
        print("6 - Listar Vendas")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_produto()
        elif opcao == "2":
            cadastrar_cliente()
        elif opcao == "3":
            cadastrar_vendedor()
        elif opcao == "4":
            listar_produtos()
        elif opcao == "5":
            registrar_venda()
        elif opcao == "6":
            listar_vendas()
        elif opcao == "0":
            print("Saindo...")
            break
        else:
            print("Opção inválida!")

def cadastrar_produto():
    try:  
        id_produto = input("Digite o ID do produto: ")
        nome = input("Nome: ")
        preco = float(input("Preço: "))
        
        produto = Produto(id_produto, nome, preco)
        produtos.append(produto)

        with open(PRODUTOS_TXT, "a", encoding="utf-8") as arquivo:
            arquivo.write(f"{id_produto};{nome};{preco}\n")

        print("Produto cadastrado e salvo!")
    except ValueError:
        print("Erro: O preço deve ser um número.")
    except Exception as e:
        print(f"Erro ao cadastrar produto: {e}")


def cadastrar_cliente():
    try:
        id_cliente = input("ID do cliente: ")
        nome = input("Nome: ")
        cpf = input("CPF: ")
        email = input("Email: ")
        
        cliente = Cliente(id_cliente, nome, cpf, email)
        clientes.append(cliente)

        with open(CLIENTES_TXT, "a", encoding="utf-8") as arquivo:
            arquivo.write(f"{id_cliente};{nome};{cpf};{email}\n")
        
        print("Cliente cadastrado e salvo!")
    except Exception as e:
        print(f"Erro ao cadastrar cliente: {e}")
   

def cadastrar_vendedor():
    try:
        id_vendedor = input("ID do vendedor: ")
        matricula = input("Matrícula: ")
        nome = input("Nome: ")
        cpf = input("CPF: ")
        email = input("Email: ")
        
        vendedor = Vendedor(id_vendedor, matricula, nome, cpf, email)
        vendedores.append(vendedor)

        with open(VENDEDORES_TXT, "a", encoding="utf-8") as arquivo:
            arquivo.write(f"{id_vendedor};{matricula};{nome};{cpf};{email}\n")
        
        print("Vendedor cadastrado e salvo!")
    except Exception as e:
        print(f"Erro ao cadastrar vendedor: {e}")


def listar_produtos():
    if not produtos:
        print("Nenhum produto cadastrado.")
        return
    
    print("\nLISTA DE PRODUTOS:")
    for p in produtos:
        print(p)

def registrar_venda():
    if not clientes or not vendedores or not produtos:
        print("ERRO: Cadastre clientes, vendedores e produtos antes de registrar uma venda.") 
        return

    id_venda = input("ID da venda: ")

    print("\nClientes disponíveis:")
    for c in clientes:
        print(c)
    cliente_id = input("Informe o ID do cliente: ")
    cliente = next((c for c in clientes if c.id_cliente == cliente_id), None)
    if not cliente:
        print("Cliente não encontrado!")
        return

    print("\nVendedores disponíveis:")
    for v in vendedores:
        print(v)
    vendedor_id = input("Informe o ID do vendedor: ")
    vendedor = next((v for v in vendedores if v.id_vendedor == vendedor_id), None)
    if not vendedor:
        print("Vendedor não encontrado!")
        return

    produtos_venda = []
    while True:
        listar_produtos()
        prod_id = input("Digite o ID do produto para adicionar ao carrinho (0 para finalizar): ")
        if prod_id == "0":
            break
        
        produto = next((p for p in produtos if p.id_produto == prod_id), None)
        if produto:
            produtos_venda.append(produto)
            print(f"{produto.nome} adicionado.")
        else:
            print("Produto não encontrado!")

    if produtos_venda:
        venda = Venda(id_venda, cliente, vendedor, produtos_venda)
        vendas.append(venda)
        print("\nVenda registrada com sucesso!")
    else:
        print("Nenhum produto selecionado. Venda cancelada.")


def listar_vendas():
    if not vendas:
        print("Nenhuma venda registrada.")
        return

    print("\nHISTÓRICO DE VENDAS:")
    for v in vendas:
        print(v)


if __name__ == "__main__":
    carregar_dados()
    menu()