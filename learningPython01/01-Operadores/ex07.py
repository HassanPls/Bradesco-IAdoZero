# ==========================================
# EXEMPLO 1: Operadores de comparação básicos
# ==========================================

# Criamos duas variáveis com valores inteiros iguais.
saldo = 200
saque = 200

# Igualdade (==): verifica se os dois valores são iguais.
print(saldo == saque)
# Saída: True (200 é igual a 200)

# Diferença (!=): verifica se os dois valores são diferentes.
print(saldo != saque)
# Saída: False (eles são iguais, então não são diferentes)

# Maior que (>): verifica se o valor da esquerda é maior que o da direita.
print(saldo > saque)
# Saída: False (200 não é maior que 200)

# Maior ou igual (>=): verifica se o valor da esquerda é maior OU igual.
print(saldo >= saque)
# Saída: True (200 é igual a 200)

# Menor que (<): verifica se o valor da esquerda é menor que o da direita.
print(saldo < saque)
# Saída: False (200 não é menor que 200)

# Menor ou igual (<=): verifica se o valor da esquerda é menor OU igual.
print(saldo <= saque)
# Saída: True (200 é igual a 200)


# ==========================================
# EXEMPLO 2: Comparações com valores diferentes
# ==========================================

# Agora vamos mudar o valor do saque para ver os resultados mudarem.
saldo = 200
saque = 100

print(saldo == saque)
# Saída: False (200 é diferente de 100)

print(saldo != saque)
# Saída: True (200 é diferente de 100)

print(saldo > saque)
# Saída: True (200 é maior que 100)

print(saldo >= saque)
# Saída: True (200 é maior que 100)

print(saldo < saque)
# Saída: False (200 não é menor que 100)

print(saldo <= saque)
# Saída: False (200 não é menor que 100)