# ==========================================
# EXEMPLO 1: Operadores aritméticos básicos
# ==========================================

# Criamos duas variáveis com valores inteiros.
produto_1 = 20
produto_2 = 10

# Adição (+)
print(produto_1 + produto_2)
# Saída: 30

# Subtração (-)
print(produto_1 - produto_2)
# Saída: 10

# Divisão real (/): sempre retorna um float (ponto flutuante).
print(produto_1 / produto_2)
# Saída: 2.0

# Divisão inteira (//): retorna apenas a parte inteira do resultado.
print(produto_1 // produto_2)
# Saída: 2

# Multiplicação (*)
print(produto_1 * produto_2)
# Saída: 200

# Módulo (%): retorna o RESTO da divisão inteira.
print(produto_1 % produto_2)
# Saída: 0 (pois 20 dividido por 10 é exato, resto 0)

# Exponenciação (**): eleva o primeiro número à potência do segundo.
print(produto_1 ** produto_2)
# Saída: 10240000000000 (20 elevado a 10)


# ==========================================
# EXEMPLO 2: Precedência de operadores (ordem das operações)
# ==========================================

# O Python segue a ordem matemática: primeiro parênteses, depois
# potenciação (**), multiplicação/divisão (*, /, //, %), e por fim soma/subtração (+, -).

# Aqui: (10 + 5) = 15, depois 15 * 4 = 60.
x = (10 + 5) * 4
print(x)
# Saída: 60

# Aqui a ordem é:
# 1) (10 / 2)   -> 5.0
# 2) (2 - 2)    -> 0
# 3) 0 ** 2     -> 0
# 4) 25 * 0     -> 0
# 5) 5.0 + 0    -> 5.0
y = (10 / 2) + 25 * ((2 - 2) ** 2)
print(y)
# Saída: 5.0