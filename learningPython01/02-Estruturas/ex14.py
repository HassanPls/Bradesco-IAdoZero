# ==========================================
# EXEMPLO 1: Loop infinito com while True, continue e break
# ==========================================

# O 'while True' cria um laço que se repetiria para sempre...
# ...a menos que seja interrompido por um 'break'.
while True:
    # Solicitamos um número ao usuário e convertemos para inteiro.
    numero = int(input("Informe um número: "))

    # 'continue' pula o restante do bloco e volta para o início do loop.
    # Aqui: se o número for PAR (resto da divisão por 2 é 0),
    # ele ignora o print e já pede um novo número.
    if numero % 2 == 0:
        continue

    # 'break' encerra o loop imediatamente.
    # Aqui: se o número for 10, o programa sai do while.
    if numero == 10:
        break

    # Este print só será executado para números ÍMPARES diferentes de 10.
    print(numero)

# Saída no terminal (exemplo de interação):
# >>> Informe um número: 4     (par -> continue, não imprime)
# >>> Informe um número: 3     (ímpar -> imprime 3)
# 3
# >>> Informe um número: 8     (par -> continue, não imprime)
# >>> Informe um número: 10    (break -> sai do loop)


# ==========================================
# EXEMPLO 2: O mesmo comportamento com 'for' (código comentado na imagem)
# ==========================================

# O trecho comentado na imagem mostra como fazer algo parecido usando 'for'
# para percorrer os números de 0 a 99 (range(100)).
# A cada número PAR, o 'continue' pula para o próximo.
# No final, imprime todos os ímpares na mesma linha, separados por espaço.

# for numero in range(100):
#     if numero % 2 == 0:
#         continue
#
#     print(numero, end=" ")

# Se descomentarmos o código acima, a saída será:
# >>> 1 3 5 7 9 11 13 15 17 19 21 23 25 27 29 31 33 35 37 39 41 43 45 47 49 51 53 55 57 59 61 63 65 67 69 71 73 75 77 79 81 83 85 87 89 91 93 95 97 99


# ==========================================
# EXEMPLO 3: Resumo prático dos controles de loop
# ==========================================

# while: repete enquanto a condição for verdadeira (ideal quando não sabemos
# quantas vezes o loop vai rodar, ex: ler dados até o usuário digitar algo).
contador = 0
while contador < 3:
    contador += 1
print(f"while terminou com contador = {contador}")
# Saída: while terminou com contador = 3

# for: percorre uma sequência (ideal quando sabemos a quantidade de iterações).
for i in range(3):
    print(f"for iteração {i}", end=" | ")
print()
# Saída: for iteração 0 | for iteração 1 | for iteração 2 | 

# break: encerra o loop imediatamente.
for i in range(10):
    if i == 4:
        break
    print(i, end=" ")
print()
# Saída: 0 1 2 3

# continue: pula a iteração atual e vai para a próxima.
for i in range(5):
    if i % 2 == 0:
        continue
    print(i, end=" ")
print()
# Saída: 1 3