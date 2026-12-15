# ==========================================
# EXEMPLO 1: Operadores lógicos básicos (and, or)
# ==========================================

# O operador 'and' (E) só retorna True se TODOS os valores forem True.
print(True and True and True)
# Saída: True

print(True and False and True)
# Saída: False (basta um False para o resultado ser False)

print(False and False and False)
# Saída: False


# O operador 'or' (OU) retorna True se PELO MENOS UM valor for True.
# Só retorna False se TODOS os valores forem False.
print(True or True or True)
# Saída: True

print(True or False or False)
# Saída: True (basta um True para o resultado ser True)

print(False or False or False)
# Saída: False


# ==========================================
# EXEMPLO 2: Expressões lógicas em um cenário real
# ==========================================

# Variáveis simulando uma conta bancária.
saldo = 1000
saque = 250
limite = 200
conta_especial = True

# A expressão abaixo verifica as regras para permitir um saque.
# Ela retorna True se:
#   (saldo >= saque E saque <= limite)  OU  (conta_especial E saldo >= saque)
exp = saldo >= saque and saque <= limite or conta_especial and saldo >= saque
print(exp)
# Saída: True
# Explicação passo a passo:
#   1000 >= 250  -> True
#   250 <= 200   -> False
#   True and False -> False
#   conta_especial (True) and 1000 >= 250 (True) -> True
#   False or True -> True

# A mesma expressão, mas com parênteses para deixar a precedência explícita.
# Parênteses ajudam na legibilidade e evitam erros de interpretação.
exp_2 = (saldo >= saque and saque <= limite) or (conta_especial and saldo >= saque)
print(exp_2)
# Saída: True (mesmo resultado, mas mais legível)


# ==========================================
# EXEMPLO 3: Dividindo a expressão em partes nomeadas
# ==========================================

# Em vez de escrever uma expressão longa de uma vez, podemos
# quebrar a lógica em variáveis com nomes descritivos.
# Isso melhora muito a legibilidade e a manutenção do código.

conta_normal_com_saldo_suficiente = saldo >= saque and saque <= limite
conta_especial_com_saldo_suficiente = conta_especial and saldo >= saque

# Agora combinamos as duas condições com 'or'.
pode_sacar = conta_normal_com_saldo_suficiente or conta_especial_com_saldo_suficiente
print(pode_sacar)
# Saída: True