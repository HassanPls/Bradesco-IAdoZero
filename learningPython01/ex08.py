# ==========================================
# EXEMPLO 1: Atribuição simples e reatribuição
# ==========================================

# Atribuição simples (=): guardamos o valor 500 na variável 'saldo'.
saldo = 500
print(saldo)
# Saída: 500

# Reatribuição: o valor anterior (500) é sobrescrito por 200.
saldo = 200
print(saldo)
# Saída: 200


# ==========================================
# EXEMPLO 2: Operadores de atribuição combinados
# ==========================================

# Os operadores de atribuição combinados fazem uma operação e
# guardam o resultado na própria variável, de forma abreviada.
# Exemplo: 'saldo += 10' é o mesmo que 'saldo = saldo + 10'.

# Atribuição com adição (+=)
saldo += 10
print(saldo)
# Saída: 210 (200 + 10)

# Atribuição com subtração (-=)
saldo -= 5
print(saldo)
# Saída: 205 (210 - 5)

# Atribuição com divisão inteira (//=)
saldo //= 2
print(saldo)
# Saída: 102 (205 // 2 descarta a parte decimal 0.5)

# Atribuição com divisão real (/=)
saldo /= 2
print(saldo)
# Saída: 51.0 (102 / 2, agora o valor é float)

# Atribuição com multiplicação (*=)
saldo *= 10
print(saldo)
# Saída: 510.0 (51.0 * 10, continua float)

# Atribuição com módulo (%=)
saldo %= 4
print(saldo)
# Saída: 2.0 (o resto da divisão de 510.0 por 4 é 2.0)

# Atribuição com exponenciação (**=)
saldo **= 2
print(saldo)
# Saída: 4.0 (2.0 elevado a 2)