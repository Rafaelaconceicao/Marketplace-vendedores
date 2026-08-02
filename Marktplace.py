
#CRUD para cadastrar vendedores
import os
import json

# Criar arquivo
def criar_arquivo(nome_do_arquivo):
    if not os.path.exists(nome_do_arquivo):
        with open(nome_do_arquivo, "w") as arquivo:
            json.dump([], arquivo)

# Ler arquivo
def ler_arquivo(nome_do_arquivo):
    with open(nome_do_arquivo, "r") as arquivo:
        return json.load(arquivo) 

# Salva dados
def salvar_dados(dados, nome_do_arquivo):
    with open(nome_do_arquivo, "w") as arquivo:
        json.dump(dados, arquivo, indent=4)

# Limprar dados
def limpar_dados(nome_do_arquivo):
    with open(nome_do_arquivo, "w") as arquivo:
        json.dump([], arquivo)


# Criando arquivo de produtos
criar_arquivo("produtos.json")
# Criando arquivo de vendedores
criar_arquivo("vendedores.json")
# Criar arquivo de entregas
criar_arquivo("entregas.json")
# Criar arquivo de carrinho de compras
criar_arquivo("carrinho_de_compras.json")

# Função que cadastra vendedor
def cadastar_vendedor():
    # Ler arquivo de vendedores
    vendedores = ler_arquivo("vendedores.json")
    # Quantidade de vendedores
    qtd=str(len(vendedores) + 1)
    # Dicionário de vendedor
    vendedor={
        "id": qtd,
        "nome": input("Digite seu nome: "),
        "cpf": input("Digite seu CPF: "),
        "email": input("Digite seu email: ")
    }
    # Adiciona vendedor a lista de vendedores
    vendedores.append(vendedor)  
    # Salva lista de vendedores
    salvar_dados(vendedores, "vendedores.json")

# Função que lista vendedores
def listar_vendedores():
    # Ler arquivo de vendedores
    vendedores=ler_arquivo("vendedores.json")
    # Verifica se existe vendedor cadastrado
    if(len(vendedores) == 0):
        print("Nenhum vendedor cadastrado.")
        return
    
    print("Listagem de vendedores: ")
    # Exibe os vendedores
    for vendedor in vendedores:
        print("--------------------------")
        print(f"nome: {vendedor["nome"]} | CPF: {vendedor["cpf"]} | e-mail: {vendedor["email"]} | id: {vendedor["id"]}")

# Função que cadastra produto
def cadastar_produto():
    # Ler arquivo de produtos
    produtos = ler_arquivo("produtos.json")
    # Quantidade de produtos
    qtd=str(len(produtos) + 1)
    # Dicionário de produto
    produto={
    "id": qtd,
    "nome": input("Digite o nome do produto: "),
    "categoria": input ("Digite a categoria do produto: "),
    "preco": float(input("Digite o preço do produto: "))
    }
    # Adiciona produto a lista de produtos
    produtos.append(produto)
    # Salva lista de produtos
    salvar_dados(produtos, "produtos.json")

# Função que lista produtos
def listar_produtos():
    # Ler arquivo de produtos
    produtos=ler_arquivo("produtos.json")

    # Verifica se existe produtos cadastrados
    if(len(produtos) == 0):
        print("Nenhum produto cadastrado")
        return
    
    print("Listagem de produtos: ")
    # Exibe produtos
    for produto in produtos:
        print("---------------------------------")                            
        print(f"nome: {produto["nome"]} | categoria: {produto["categoria"]} | preço: {produto["preco"]} | id: {produto["id"]}")


# Buscar produto
def buscar_produto(id):
    # Ler arquivo de produtos
    produtos = ler_arquivo("produtos.json")
    # Busca produto
    for produto in produtos:
        if(produto["id"] == id):
            return produto
    return {}

# Buscar vendedor
def buscar_vendedor(id):
    # Ler arquivo de vendedors
    vendedores = ler_arquivo("vendedores.json")
    # Busca vendedor
    for vendedor in vendedores:
        if(vendedor["id"] == id):
            return vendedor
    return {}

# Função que calcula o valor do frete
def calcular_frete(valor_compra, distancia_km):

    # Taxa base
    taxa_base = 10

    # Verifica se distância é menor ou igual a 5km
    if distancia_km <= 5:
        # Aplica taxa base
        frete = taxa_base

    # Verifica se distância é menor ou igual a 20km
    elif distancia_km <= 20:
        # aplica taxa base mais adicional
        frete = taxa_base + (distancia_km * 1.5)

    # Se distância for maior que 20km aplica taxa base mais adicional
    else:
        frete = taxa_base + (distancia_km * 2)

    # Frete grátis acima de 500
    if valor_compra >= 500:
        frete = 0

    return round(frete, 2)


# Registrar venda
def escolher_produtos():
    # Ler carrinho de compras
    carrinho_de_compras = ler_arquivo("carrinho_de_compras.json")
    print("Escolha o produto que deseja comprar.")
    # Listagem de produtos
    listar_produtos()
    # ID do produto
    id_escolha = input("Escolha o id do produto ou digite 0 para finalizar: ")
    # Finaliza compra
    if(id_escolha == "0"):
        return
    # Busca produto
    produto = buscar_produto(id_escolha)
    # Carrinho de produtos
    carrinho_de_compras.append(produto)
    # Salva dados de carrinho de compras
    salvar_dados(carrinho_de_compras, "carrinho_de_compras.json")
    escolher_produtos()


# Registrar venda
def registrar_venda():

    # Verifica se exite vendedores
    vendedores = ler_arquivo("vendedores.json")
    if(len(vendedores) == 0):
        print("Para registra venda é necessário cadastrar vendedor!")
        return
    
    # Verifica se exite produtps
    produtos = ler_arquivo("produtos.json")
    if(len(produtos) == 0):
        print("Para registra venda é necessário cadastrar produto!")
        return
    
    # Limpa os dados do carrinho de compra
    limpar_dados("carrinho_de_compras.json")
    # Escolher produtos do carrinho de compras
    escolher_produtos()
    # Carrinho de compras
    carrinho_de_compras = ler_arquivo("carrinho_de_compras.json")

    # Cancela compra se nenhum produto foi selecionado
    if(len(carrinho_de_compras) == 0):
        print("Nenhuma venda registrada!")
        return

    # Escolha de vendedor
    listar_vendedores()
    id_escolha = input("Escolha o id do vendedor: ")
    # Buscar vendedor
    vendedor = buscar_vendedor(id_escolha)
    # Processar entrega
    processar_entregas(carrinho_de_compras, vendedor)


#processar entregas 
def processar_entregas(carrinho_de_compras, vendedor):
    # Ler arquivo de entregas
    entregas = ler_arquivo("entregas.json")
    # Distância de entrega
    distancia = float(input("Informe a distância em Km: "))

    # Valor de compra
    valor_compra = 0
    # Cálcula valor de compra
    for produto in carrinho_de_compras:
        valor_compra += float(produto["preco"])
    
    # Quantidade de entregas
    qtd = str(len(entregas) + 1)

    # Entrega
    entrega = {
        "id": qtd,
        "vendedor": vendedor,
        "produtos": carrinho_de_compras,
        "distancia": distancia,
        "valor_compra": valor_compra,
        "frete": calcular_frete(valor_compra, distancia),
        "status_entrega": "pendente"
    }
    # Adiciona entrega a lista de entregas
    entregas.append(entrega)
    salvar_dados(entregas, "entregas.json")


#relatório de vendas
def relatorio_vendas():

    # Ler arquivo de entregas
    entregas = ler_arquivo("entregas.json")

    # Verifica se exite entregas
    if(len(entregas) == 0):
        print("Nenhuma venda foi realizada!")
        return
    
    # Pega lista de produtos
    for entrega in entregas:
        print(f"{entrega["id"]}º entrega ------------------")
        print(f"Vendedor: {entrega["vendedor"]["nome"]}")
        # Lista de produtos
        produtos = []
        # Adiciona produto na lista
        for item in entrega["produtos"]:
            produtos.append(item["nome"])
            
        print(f"Produtos: {produtos}")
        print(f"Valor de compra: R${entrega["valor_compra"]}")
        print(f"Valor do frete: R${entrega["frete"]}")
        print(f"Distância: {entrega["distancia"]}Km")
        print(f"Status da entrega: {entrega["status_entrega"]}")


# Menu do Marktplace
def menu():

    while True:

        print("\n========= SISTEMA =========")
        print("1 - Cadastrar vendedor")
        print("2 - Listar vendedores")
        print("3 - Cadastrar produto")
        print("4 - Listar produtos")
        print("5 - Registrar venda")
        print("6 - Relatório vendas")
        print("0 - Sair")

        opcao = input("Escolha: ")

        # Cadastrar vendedor
        if opcao == "1":
            cadastar_vendedor()
        # Listar vendedores
        elif opcao == "2":
            listar_vendedores()
        # Cadastrar produto
        elif opcao == "3":
            cadastar_produto()
        # Listar produtos
        elif opcao == "4":
            listar_produtos()
        # Registrar venda
        elif opcao == "5":
            registrar_venda()
        # Relatório de vendas
        elif opcao == "6":
            relatorio_vendas()
        elif opcao == "0":
            break

        else:
            print("Opção inválida.")

menu()