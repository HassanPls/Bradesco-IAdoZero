# ==========================================
# LISTA BASE PARA OS EXEMPLOS
# ==========================================
frutas = ["laranja", "maca", "uva", "banana"]
print(frutas)
# Saída: ['laranja', 'maca', 'uva', 'banana']


# ==========================================
# 1. append() — adiciona um item ao FINAL da lista
# ==========================================
# Altera a lista original e retorna None.
frutas.append("pera")
print(frutas)
# Saída: ['laranja', 'maca', 'uva', 'banana', 'pera']


# ==========================================
# 2. copy() — cria uma cópia RASA (shallow copy) da lista
# ==========================================
# Útil para modificar uma cópia sem afetar a lista original.
frutas_copia = frutas.copy()
frutas_copia.append("kiwi")

print("Original:", frutas)
# Saída: Original: ['laranja', 'maca', 'uva', 'banana', 'pera']

print("Cópia:   ", frutas_copia)
# Saída: Cópia:    ['laranja', 'maca', 'uva', 'banana', 'pera', 'kiwi']


# ==========================================
# 3. count() — conta quantas vezes um valor aparece na lista
# ==========================================
numeros = [1, 2, 2, 3, 4, 2, 5]

print(numeros.count(2))
# Saída: 3 (o número 2 aparece 3 vezes)

print(numeros.count(10))
# Saída: 0 (não aparece nenhuma vez)


# ==========================================
# 4. extend() — adiciona vários itens de outro iterável ao FINAL
# ==========================================
# Diferente de append(), que adiciona o iterável inteiro como UM item.
lista_a = [1, 2, 3]
lista_b = [4, 5, 6]

lista_a.extend(lista_b)
print(lista_a)
# Saída: [1, 2, 3, 4, 5, 6]

# Comparação com append():
lista_c = [1, 2, 3]
lista_c.append(lista_b)
print(lista_c)
# Saída: [1, 2, 3, [4, 5, 6]]  (a lista_b virou um único elemento)


# ==========================================
# 5. index() — retorna o índice da PRIMEIRA ocorrência de um valor
# ==========================================
# Gera ValueError se o valor não existir na lista.
print(frutas.index("uva"))
# Saída: 2

# Opcionalmente, podemos passar início e fim: index(valor, inicio, fim)
print(numeros.index(2, 2))   # procura a partir do índice 2
# Saída: 2 (o primeiro 2 a partir do índice 2 está na posição 2)

# Se o valor não existir:
# frutas.index("melancia")  # -> ValueError: 'melancia' is not in list


# ==========================================
# 6. pop() — remove e RETORNA o item de um índice (padrão: último)
# ==========================================
lista_pop = ["a", "b", "c", "d"]

ultimo = lista_pop.pop()
print("Removido:", ultimo)
# Saída: Removido: d

print(lista_pop)
# Saída: ['a', 'b', 'c']

# Também podemos passar um índice específico:
primeiro = lista_pop.pop(0)
print("Removido:", primeiro)
# Saída: Removido: a

print(lista_pop)
# Saída: ['b', 'c']


# ==========================================
# 7. remove() — remove a PRIMEIRA ocorrência de um valor
# ==========================================
# Diferente de pop(), remove pelo VALOR (não pelo índice) e não retorna nada.
lista_remove = ["a", "b", "c", "b"]

lista_remove.remove("b")
print(lista_remove)
# Saída: ['a', 'c', 'b'] (removeu apenas o primeiro "b")

# Se o valor não existir, gera ValueError:
# lista_remove.remove("z")  # -> ValueError: list.remove(x): x not in list


# ==========================================
# 8. reverse() — inverte a ordem dos elementos IN PLACE
# ==========================================
# Altera a própria lista (não retorna uma nova).
lista_reverse = [1, 2, 3, 4]

lista_reverse.reverse()
print(lista_reverse)
# Saída: [4, 3, 2, 1]

# Equivalente usando fatiamento (cria nova lista):
print(lista_reverse[::-1])
# Saída: [1, 2, 3, 4]


# ==========================================
# 9. sort() — ordena a lista IN PLACE
# ==========================================
# Altera a própria lista. Por padrão, ordem crescente.
lista_sort = [3, 1, 4, 1, 5, 9, 2]

lista_sort.sort()
print(lista_sort)
# Saída: [1, 1, 2, 3, 4, 5, 9]

# Ordem decrescente com reverse=True:
lista_sort.sort(reverse=True)
print(lista_sort)
# Saída: [9, 5, 4, 3, 2, 1, 1]

# Ordenando strings:
nomes = ["Guilherme", "Ana", "Carlos"]
nomes.sort()
print(nomes)
# Saída: ['Ana', 'Carlos', 'Guilherme']

# Ordenando com chave personalizada (key):
palavras = ["banana", "kiwi", "abacaxi", "uva"]
palavras.sort(key=len)   # ordena pelo tamanho da palavra
print(palavras)
# Saída: ['uva', 'kiwi', 'banana', 'abacaxi']


# ==========================================
# 10. len() — retorna o tamanho (quantidade de itens) da lista
# ==========================================
# É uma função embutida (built-in), não um método da lista.
print(len(frutas))
# Saída: 5

print(len([]))
# Saída: 0


# ==========================================
# 11. sorted() — retorna uma NOVA lista ordenada
# ==========================================
# Não altera a lista original. É uma função built-in (funciona com qualquer iterável).
original = [3, 1, 4, 1, 5]

ordenada = sorted(original)
print("Original:", original)
# Saída: Original: [3, 1, 4, 1, 5]

print("Ordenada:", ordenada)
# Saída: Ordenada: [1, 1, 3, 4, 5]

# Também aceita reverse e key:
print(sorted(original, reverse=True))
# Saída: [5, 4, 3, 1, 1]

print(sorted(palavras, key=len))
# Saída: ['uva', 'kiwi', 'banana', 'abacaxi']