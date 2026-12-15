# ==========================================
# EXEMPLO 1: Fatiamento de strings (Slicing)
# ==========================================

# Criamos uma string com nome e sobrenome.
# Lembre-se: o índice em Python sempre começa em 0.
nome = "Guilherme Arthur de Carvalho"

# Acessando um caractere específico pelo índice.
# Índice 0 é o primeiro caractere ('G').
print(nome[0])
# Saída: G

# Índices negativos contam a partir do final da string.
# Índice -2 é o penúltimo caractere ('l').
print(nome[-2])
# Saída: l

# Fatiamento [inicio:fim]: pega do índice 'inicio' até 'fim - 1' (o fim é exclusivo).
# Aqui: do índice 0 até o 8 (9 exclusive) -> "Guilherme" (com o espaço).
print(nome[:9])
# Saída: "Guilherme"

# Omitindo o 'inicio': começa do índice 0.
# Aqui: do índice 10 até o final -> "Arthur de Carvalho".
print(nome[10:])
# Saída: "Arthur de Carvalho"

# Fatiamento [inicio:fim]: do índice 10 até 15 (16 exclusive).
# Aqui: pega "Arthur".
print(nome[10:16])
# Saída: "Arthur"

# Fatiamento [inicio:fim:passo]: o terceiro valor é o 'passo' (step).
# Aqui: do índice 10 até 15, pulando de 2 em 2.
print(nome[10:16:2])
# Saída: "Atr"

# Omitindo inicio e fim: pega a string inteira.
print(nome[:])
# Saída: "Guilherme Arthur de Carvalho"

# Passo negativo (-1): inverte a string (lê de trás para frente).
print(nome[::-1])
# Saída: "ohlavraC ed ruhtrA emrehliuG"