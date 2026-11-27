# Operações com listas: append, insert, modificar, del, remove, pop e clear

# ===== PARTE 01 =====

# Lista inicial
nomes = ["Joaquim", "Maria", "Ana"]
print("Lista inicial:", nomes)

# Adicionando elementos
nomes.append("Carlos")  # Adiciona ao final
print("Após append:", nomes)

nomes.insert(1, "Fernanda")  # Insere "Fernanda" na posição 1
print("Após insert:", nomes)

# Modificando elementos
nomes[2] = "Paulo"  # Modifica o elemento no índice 2
print("Após modificação:", nomes)

# ===== PARTE 02 =====

# Removendo elementos
del nomes[3]  # Remove o elemento no índice 3
print("Após del:", nomes)

# "Maria" já foi substituída por "Paulo" na Parte 01,
# então removemos "Fernanda", que ainda está na lista
nomes.remove("Fernanda")  # Remove a primeira ocorrência de "Fernanda"
print("Após remove:", nomes)

removido = nomes.pop(1)  # Remove e retorna o elemento no índice 1
print(f"Após pop (removido '{removido}'):", nomes)

nomes.clear()  # Esvazia a lista
print("Após clear:", nomes)
