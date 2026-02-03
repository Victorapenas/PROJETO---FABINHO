import json
import os

# Define o nome do arquivo JSON para persistência [cite: 23]
DB = "estoque.json"

# -------- 3.2 Funcionalidades CRUD --------

# 1. carregar() - ler o arquivo JSON [cite: 26]
def carregar():
    if not os.path.exists(DB):
        return []
    with open(DB, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except (json.JSONDecodeError, ValueError):
            return []

# 2. salvar(lista) - salvar no JSON [cite: 28]
def salvar(lista):
    with open(DB, "w", encoding="utf-8") as f:
        json.dump(lista, f, indent=2, ensure_ascii=False)

# 3. listar(lista) - listar todos os registros [cite: 29]
def listar(lista):
    if not lista:
        print("\n--- Estoque Vazio ---")
        return
    print("\n--- Lista de Produtos ---")
    for item in lista:
        # Exibe os dados formatados do dicionário [cite: 22]
        print(f"ID: {item['id']} | Produto: {item['nome']} | Qtd: {item['quantidade']} | Preço: R$ {item['preco']:.2f}")

# 4. criar(lista, ...) - criar novo item [cite: 30]
def criar(lista, nome, quantidade, preco):
    # Lógica de ID obrigatória: len(lista) + 1 
    novo_id = len(lista) + 1
    
    # Criação do dicionário para representar o item [cite: 22]
    item = {
        "id": novo_id, 
        "nome": nome, 
        "quantidade": int(quantidade), 
        "preco": float(preco)
    }
    
    lista.append(item) # Adiciona na lista [cite: 21]
    salvar(lista)
    return item

# 5. ler(lista, id) - retornar item pelo ID [cite: 31]
def ler(lista, item_id):
    for item in lista:
        if item["id"] == item_id:
            return item
    return None

# 6. atualizar(lista, id, ...) - modificar campos [cite: 32]
def atualizar(lista, item_id, nome=None, quantidade=None, preco=None):
    for item in lista:
        if item["id"] == item_id:
            # Só atualiza se o valor não for vazio (tratamento básico)
            if nome:
                item["nome"] = nome
            if quantidade:
                item["quantidade"] = int(quantidade)
            if preco:
                item["preco"] = float(preco)
            salvar(lista)
            return item
    return None

# 7. deletar(lista, id) - excluir item [cite: 33]
def deletar(lista, item_id):
    for item in lista:
        if item["id"] == item_id:
            lista.remove(item)
            salvar(lista)
            return True
    return False

# -------- 3.3 Menu no Terminal --------
def menu():
    lista = carregar()
    while True:
        print("\n=== CONTROLE DE ESTOQUE ===")
        print("1 - Listar Produtos")  # [cite: 36]
        print("2 - Adicionar Produto") # [cite: 37]
        print("3 - Buscar por ID")     # [cite: 38]
        print("4 - Atualizar Produto") # [cite: 39]
        print("5 - Deletar Produto")   # [cite: 40]
        print("0 - Sair")              # [cite: 41]
        
        op = input("Opção > ").strip()

        # Opção 1: Listar
        if op == "1":
            listar(lista)

        # Opção 2: Criar
        elif op == "2":
            print("\n--- Novo Produto ---")
            nome = input("Nome do produto: ").strip()
            qtd_str = input("Quantidade: ").strip()
            preco_str = input("Preço: ").strip()

            # Tratamento de erro: campos vazios [cite: 50]
            if not nome or not qtd_str or not preco_str:
                print("ERRO: Todos os campos são obrigatórios.")
                continue
            
            # Tratamento de erro: validação numérica simples
            try:
                criado = criar(lista, nome, qtd_str, preco_str)
                print(f"Sucesso! Produto '{criado['nome']}' cadastrado com ID {criado['id']}.")
            except ValueError:
                print("ERRO: Quantidade e Preço devem ser números válidos.")

        # Opção 3: Ler por ID
        elif op == "3":
            try:
                item_id = int(input("Digite o ID do produto: ").strip())
                item = ler(lista, item_id)
                if item:
                    print(f"\nENCONTRADO: {item}")
                else:
                    print("\nERRO: ID não encontrado. [cite: 49]")
            except ValueError:
                print("ERRO: Digite um número válido para o ID. [cite: 48]")

        # Opção 4: Atualizar
        elif op == "4":
            try:
                item_id = int(input("ID do produto a atualizar: ").strip())
            except ValueError:
                print("ERRO: ID inválido.")
                continue

            item_atual = ler(lista, item_id)
            if not item_atual:
                print("Produto não encontrado.")
                continue
            
            print(f"Editando: {item_atual['nome']} (Pressione Enter para manter o valor atual)")
            
            novo_nome = input("Novo nome: ").strip()
            nova_qtd = input("Nova quantidade: ").strip()
            novo_preco = input("Novo preço: ").strip()

            resultado = atualizar(lista, item_id, 
                                  novo_nome if novo_nome else None, 
                                  nova_qtd if nova_qtd else None, 
                                  novo_preco if novo_preco else None)
            
            print("Produto atualizado com sucesso!" if resultado else "Erro ao atualizar.")

        # Opção 5: Deletar
        elif op == "5":
            try:
                item_id = int(input("ID do produto a deletar: ").strip())
                if deletar(lista, item_id):
                    print("Produto removido do estoque.")
                else:
                    print("Produto não encontrado.")
            except ValueError:
                print("ID inválido.")

        # Opção 0: Sair
        elif op == "0":
            print("Encerrando sistema...")
            break

        else:
            print("Opção inválida.")

if __name__ == "__main__":
    menu()