# ==========================================
# EXEMPLO 1: Conversão explícita (Type Casting)
# ==========================================

# A função int() converte um valor para inteiro.
# Ao passar um float (ponto flutuante), a parte decimal é descartada (truncada, não arredondada).
print(int(1.97348728))
# Saída: 1

# Também podemos converter uma string que contém um número inteiro válido.
print(int("10"))
# Saída: 10

# A função float() converte para número decimal (ponto flutuante).
# Funciona tanto com strings numéricas quanto com inteiros.
print(float("10.10"))
# Saída: 10.1

print(float(100))
# Saída: 100.0


# ==========================================
# EXEMPLO 2: Verificando o tipo com type() e str()
# ==========================================

# Criamos uma variável com um valor inteiro.
valor = 10

# Usamos str() para converter o inteiro em uma string (texto).
valor_str = str(valor)

# A função type() mostra qual é o tipo do objeto.
# Aqui vemos a diferença: 'valor' é int e 'valor_str' é str.
print(type(valor))
# Saída: <class 'int'>

print(type(valor_str))
# Saída: <class 'str'>


# ==========================================
# EXEMPLO 3: Divisão comum vs. Divisão inteira
# ==========================================

# O operador '/' sempre retorna um float (divisão real).
print(100 / 2)
# Saída: 50.0

# O operador '//' faz a divisão inteira (floor division):
# retorna apenas a parte inteira do resultado, descartando o resto decimal.
print(100 // 2)
# Saída: 50

# Exemplo onde a diferença fica mais clara:
print(100 / 3)
# Saída: 33.333333333333336

print(100 // 3)
# Saída: 33