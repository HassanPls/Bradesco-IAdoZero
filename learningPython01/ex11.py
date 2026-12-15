# ==========================================
# EXEMPLO 1: Operadores de associação (in e not in)
# ==========================================

# Criamos uma lista de frutas e uma string com o nome de um curso.
frutas = ["limao", "uva"]
curso = "Curso de python"

# O operador 'not in' verifica se um item NÃO está presente na coleção/sequência.
print("laranja" not in frutas)
# Saída: True ("laranja" não está na lista de frutas)

# O operador 'in' verifica se um item ESTÁ presente na coleção/sequência.
print("limao" in frutas)
# Saída: True ("limao" está na lista)

# Funciona também com strings (verifica se a substring existe dentro do texto).
# ATENÇÃO: a comparação diferencia maiúsculas de minúsculas (case-sensitive).
print("Python" in curso)
# Saída: False (pois no texto está "python" com 'p' minúsculo)

# Se usarmos a grafia exata que está na string, o resultado é True:
print("python" in curso)
# Saída: True


# ==========================================
# EXEMPLO 2: Verificando em dicionários e tuplas
# ==========================================

# Em dicionários, o operador 'in' verifica por padrão se a CHAVE existe (não o valor).
pessoa = {"nome": "Guilherme", "idade": 28}

print("nome" in pessoa)
# Saída: True (a chave "nome" existe no dicionário)

print("Guilherme" in pessoa)
# Saída: False ("Guilherme" é um valor, não uma chave)

# Em tuplas também funciona normalmente:
numeros = (1, 2, 3, 4, 5)

print(3 in numeros)
# Saída: True

print(10 not in numeros)
# Saída: True


# ==========================================
# EXEMPLO 3: Uso prático com if (validação)
# ==========================================

# É muito comum usar 'in' e 'not in' em estruturas condicionais para validar dados.
fruta_desejada = "uva"

if fruta_desejada in frutas:
    print(f"A fruta '{fruta_desejada}' está disponível.")
else:
    print(f"A fruta '{fruta_desejada}' NÃO está disponível.")

# Saída: A fruta 'uva' está disponível.