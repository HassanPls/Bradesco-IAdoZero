# ==========================================
# EXEMPLO 1: Entrada de dados com input()
# ==========================================

# A função input() exibe uma mensagem no terminal e aguarda o usuário digitar algo.
# IMPORTANTE: o valor retornado pelo input() é SEMPRE uma string (texto),
# mesmo que o usuário digite um número.
nome = input("Informe o seu nome: ")
idade = input("Informe a sua idade: ")

# Saída no terminal (exemplo de digitação do usuário):
# >>> Informe o seu nome: Guilherme
# >>> Informe a sua idade: 28


# ==========================================
# EXEMPLO 2: Saída de dados com print() e seus parâmetros
# ==========================================

# Por padrão, o print() separa os valores com um espaço e termina com uma quebra de linha (\n).
print(nome, idade)
# Saída: Guilherme 28

# O parâmetro 'end' define o que será impresso NO FINAL da linha.
# Por padrão é '\n' (quebra de linha). Aqui trocamos por ' ... \n'.
print(nome, idade, end=" ... \n")
# Saída: Guilherme 28 ...

# O parâmetro 'sep' define o SEPARADOR entre os valores impressos.
# Por padrão é um espaço ' '. Aqui trocamos por '#'.
print(nome, idade, sep="#", end=" ... \n")
# Saída: Guilherme#28 ...

# Podemos combinar 'sep' e 'end'. Se omitirmos o 'end', ele volta ao padrão (\n).
print(nome, idade, sep="#")
# Saída: Guilherme#28


# ==========================================
# EXEMPLO 3: Boa prática — convertendo o input para inteiro
# ==========================================

# Como vimos, input() retorna string. Se precisarmos fazer cálculos,
# devemos converter o valor usando int() ou float().
nome = input("Informe o seu nome: ")
idade = int(input("Informe a sua idade: "))  # convertendo para inteiro

# Agora podemos fazer operações matemáticas com a idade.
print(f"{nome} tem {idade} anos e, em 10 anos, terá {idade + 10} anos.")
# Saída (exemplo):
# >>> Guilherme tem 28 anos e, em 10 anos, terá 38 anos.