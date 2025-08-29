## Made by Tezlimão 🍋‍🟩 ##

import random
import palavras
import unicodedata

def remover_acentos(texto):
    return ''.join(c for c in unicodedata.normalize('NFD', texto)
                   if unicodedata.category(c) != 'Mn')


class Main:
    print("============= Bem vindo ao Termo! =============")
    print("Com qual opção você quer jogar?")
    escolha = input("3, 4, 5, 6 ou 7 letras? ")

    if escolha == "3":
        palavra = random.choice(palavras.Letras_3)
    elif escolha == "4":
        palavra = random.choice(palavras.Letras_4)
    elif escolha == "5":
        palavra = random.choice(palavras.Letras_5)
    elif escolha == "6":
        palavra = random.choice(palavras.Letras_6)
    elif escolha == "7":
        palavra = random.choice(palavras.Letras_7)
    else:
        print("Opção inválida. Escolha entre 3, 4, 5, 6 ou 7.")
        quit()

    @staticmethod
    def jogar():
        tentativas = 6
        palavra_original = Main.palavra.lower()
        palavra = remover_acentos(palavra_original)
        historico = []

        print(f"A palavra tem {len(palavra)} letras.")

        while tentativas > 0:
            palpite = input(f"\nDigite uma palavra de {len(palavra)} letras: ").lower()
            palpite_sem_acento = remover_acentos(palpite)

            if len(palpite_sem_acento) != len(palavra):
                print("⚠️ Tamanho incorreto!")
                continue

            cont_letras = {}
            for l in palavra:
                cont_letras[l] = cont_letras.get(l, 0) + 1

            resultado = [None] * len(palavra)

            for i in range(len(palavra)):
                if palpite_sem_acento[i] == palavra[i]:
                    resultado[i] = f"🟩{palpite[i].upper()}"
                    cont_letras[palavra[i]] -= 1

            for i in range(len(palavra)):
                if resultado[i] is None:
                    letra = palpite_sem_acento[i]
                    if letra in cont_letras and cont_letras[letra] > 0:
                        resultado[i] = f"🟨{palpite[i].upper()}"
                        cont_letras[letra] -= 1
                    else:
                        resultado[i] = f"⬜{palpite[i].upper()}"

            linha = " ".join(resultado)
            historico.append(linha)

            print("\n===== Histórico =====")
            for tentativa in historico:
                print(tentativa)

            if all(r.startswith("🟩") for r in resultado):
                print(f"\n🎉 Parabéns! Você acertou a palavra: {palavra_original}")
                return

            tentativas -= 1
            print(f"Tentativas restantes: {tentativas}")

        print(f"\n❌ Suas tentativas acabaram! A palavra era: {palavra_original}")

    @staticmethod
    def listar_palavras():
        escolha = input("Com quantas letras você quer ver as palavras? (3, 4, 5, 6 ou 7): ")
        if escolha == "3":
            print("\nPalavras de 3 letras:")
            print(", ".join(palavras.Letras_3))
        elif escolha == "4":
            print("\nPalavras de 4 letras:")
            print(", ".join(palavras.Letras_4))
        elif escolha == "5":
            print("\nPalavras de 5 letras:")
            print(", ".join(palavras.Letras_5))
        elif escolha == "6":
            print("\nPalavras de 6 letras:")
            print(", ".join(palavras.Letras_6))
        elif escolha == "7":
            print("\nPalavras de 7 letras:")
            print(", ".join(palavras.Letras_7))
        else:
            print("Opção inválida. Escolha entre 3, 4, 5, 6 ou 7.")

    @staticmethod
    def menu():
        while True:
            print("\n===== Menu =====")
            print("1. Jogar")
            print("2. Listar palavras")
            print("3. Sair")
            escolha = input("Escolha uma opção: ")

            if escolha == "1":
                Main.jogar()
            elif escolha == "2":
                Main.listar_palavras()
            elif escolha == "3":
                print("Obrigado por jogar o PyTerm! Até a próxima.")
                break


Main.menu()
