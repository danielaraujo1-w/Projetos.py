# Batalha Pokémon

# Constantes do jogo
VIDA_MAXIMA = 100
DANO_JOGADOR = 20
CURA = 10
DANO_COMPUTADOR = 15

# ===== ESCOLHA DO POKÉMON =====
print("=== ESCOLHA SEU POKEMON ===")
print("[1] Charmander")
print("[2] Squirtle")
print("[3] Bulbasaur")

escolha = input("\nDigite sua escolha: ")

# Repete até o jogador digitar uma opção válida
while escolha != "1" and escolha != "2" and escolha != "3":
    print("Opção inválida!")
    escolha = input("Digite sua escolha: ")

if escolha == "1":
    pokemon = "Charmander"
elif escolha == "2":
    pokemon = "Squirtle"
else:
    pokemon = "Bulbasaur"

print(f"\nVocê escolheu {pokemon}!")
print("O computador escolheu Pikachu!")

# Vida inicial dos dois
vida_jogador = VIDA_MAXIMA
vida_computador = VIDA_MAXIMA

# ===== BATALHA =====
while vida_jogador > 0 and vida_computador > 0:
    print("\n=== MENU DE BATALHA ===")
    print(f"Sua vida: {vida_jogador}")
    print(f"Vida do computador: {vida_computador}")
    print("\n[1] Atacar")
    print("[2] Curar")
    print("[3] Fugir")

    acao = input("\nEscolha sua ação: ")

    if acao == "1":
        # Jogador ataca
        vida_computador = vida_computador - DANO_JOGADOR
        print("\nVocê atacou!")
    elif acao == "2":
        # Jogador cura, mas a vida não passa de 100
        vida_jogador = vida_jogador + CURA
        if vida_jogador > VIDA_MAXIMA:
            vida_jogador = VIDA_MAXIMA
        print("\nVocê se curou!")
    elif acao == "3":
        print("\nVocê fugiu da batalha!")
        break  # encerra a batalha
    else:
        print("\nOpção inválida! Tente novamente.")
        continue  # volta ao menu sem o computador atacar

    # O computador ataca automaticamente, se ainda estiver vivo
    if vida_computador > 0:
        vida_jogador = vida_jogador - DANO_COMPUTADOR
        print("O computador atacou!")

# Evita mostrar vida negativa
if vida_jogador < 0:
    vida_jogador = 0
if vida_computador < 0:
    vida_computador = 0

# ===== RESULTADO FINAL =====
if acao != "3":
    print("\n=== FIM DA BATALHA ===")
    print(f"Sua vida: {vida_jogador}")
    print(f"Vida do computador: {vida_computador}")

    if vida_computador == 0:
        print(f"Parabéns! {pokemon} venceu o Pikachu!")
    else:
        print("Você foi derrotado pelo Pikachu...")
