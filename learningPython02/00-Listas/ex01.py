# ==========================================
# EXEMPLO 1: Criando listas de diferentes formas
# ==========================================

# Lista literal com strings.
frutas = ["laranja", "maca", "uva"]
print(frutas)
# Saída: ['laranja', 'maca', 'uva']

# Lista vazia (pode ser preenchida depois com append, por exemplo).
frutas = []
print(frutas)
# Saída: []

# Convertendo uma string em lista de caracteres com list().
letras = list("python")
print(letras)
# Saída: ['p', 'y', 't', 'h', 'o', 'n']

# Convertendo um range em lista de números com list(range()).
numeros = list(range(10))
print(numeros)
# Saída: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

# Lista heterogênea (com tipos diferentes: str, int, bool).
carro = ["Ferrari", "F8", 4200000, 2020, 2900, "São Paulo", True]
print(carro)
# Saída: ['Ferrari', 'F8', 4200000, 2020, 2900, 'São Paulo', True]


# ==========================================
# EXEMPLO 2: Fatiamento de listas (Slicing)
# ==========================================

# A mesma sintaxe de fatiamento das strings funciona em listas:
# lista[inicio:fim:passo] (o índice 'fim' é exclusivo).

# Primeiros 3 elementos (índices 0, 1, 2).
print(frutas[:3])
# Saída: ['laranja', 'maca', 'uva'] (após recriar a lista, veja abaixo)

frutas = ["laranja", "maca", "uva", "banana", "pera"]

print(frutas[1:4])
# Saída: ['maca', 'uva', 'banana']

# Do índice 2 até o final.
print(frutas[2:])
# Saída: ['uva', 'banana', 'pera']

# Do início até o índice 2 (exclusivo).
print(frutas[:2])
# Saída: ['laranja', 'maca']

# Fatiamento com passo (de 2 em 2).
print(frutas[::2])
# Saída: ['laranja', 'uva', 'pera']

# Invertendo a lista com passo negativo.
print(frutas[::-1])
# Saída: ['pera', 'banana', 'uva', 'maca', 'laranja']

# Fatiamento de uma lista heterogênea (pegando apenas os 3 primeiros itens do carro).
print(carro[:3])
# Saída: ['Ferrari', 'F8', 4200000]


# ==========================================
# EXEMPLO 3: Filtros em listas (List Comprehension e filter)
# ==========================================

# 3.1) Filtrando com List Comprehension (jeito mais idiomático em Python):
# Sintaxe: [expressao for item in lista if condicao]

# Pegando apenas os números pares de 'numeros'.
pares = [n for n in numeros if n % 2 == 0]
print(pares)
# Saída: [0, 2, 4, 6, 8]

# Pegando apenas as frutas que começam com a letra 'm'.
com_m = [f for f in frutas if f.startswith("m")]
print(com_m)
# Saída: ['maca']

# Filtrando a lista 'carro' para pegar apenas os itens do tipo string.
apenas_strings = [item for item in carro if isinstance(item, str)]
print(apenas_strings)
# Saída: ['Ferrari', 'F8', 'São Paulo']

# Filtrando valores maiores que 1000 na lista 'carro' (apenas int).
caros = [item for item in carro if isinstance(item, int) and item > 1000]
print(caros)
# Saída: [4200000, 2020, 2900]


# 3.2) Filtrando com a função built-in filter():
# filter(funcao, iteravel) retorna um iterador; usamos list() para converter.
pares_filter = list(filter(lambda n: n % 2 == 0, numeros))
print(pares_filter)
# Saída: [0, 2, 4, 6, 8]

# Filtrando strings não vazias em uma lista (exemplo comum).
entradas = ["", "python", " ", "lista", ""]
validas = list(filter(lambda x: x.strip() != "", entradas))
print(validas)
# Saída: ['python', 'lista']