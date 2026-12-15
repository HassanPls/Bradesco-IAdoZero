# ==========================================
# EXEMPLO 1: Operadores de identidade (is e is not)
# ==========================================

# Criamos duas variáveis com o mesmo valor inteiro 1000.
saldo = 1000
limite = 1000

# O operador 'is' verifica se as duas variáveis apontam para o MESMO
# objeto na memória (identidade), e NÃO apenas se têm o mesmo valor.
print(saldo is limite)
# Saída: True
# Explicação: o Python armazena (em cache) pequenos inteiros e, neste caso,
# ambas as variáveis apontam para o mesmo objeto na memória.

# O operador 'is not' é o inverso do 'is': verifica se NÃO são o mesmo objeto.
print(saldo is not limite)
# Saída: False
# Explicação: como elas apontam para o mesmo objeto, 'is not' retorna False.


# ==========================================
# EXEMPLO 2: Diferença entre '==' (valor) e 'is' (identidade)
# ==========================================

# Atenção: '==' compara VALORES; 'is' compara IDENTIDADE (endereço de memória).

# Criando duas listas com o mesmo conteúdo.
lista_1 = [1, 2, 3]
lista_2 = [1, 2, 3]

# Comparação de VALOR (==): as listas têm os mesmos elementos?
print(lista_1 == lista_2)
# Saída: True

# Comparação de IDENTIDADE (is): são o mesmo objeto na memória?
print(lista_1 is lista_2)
# Saída: False (são objetos diferentes, criados separadamente)

# Se fizermos uma lista apontar para a outra, a identidade passa a ser a mesma.
lista_3 = lista_1
print(lista_1 is lista_3)
# Saída: True (agora as duas variáveis apontam para o mesmo objeto)


# ==========================================
# EXEMPLO 3: Verificação comum com o valor None
# ==========================================

# O uso mais recomendado de 'is' é para comparar com None (ausência de valor).
resultado = None

print(resultado is None)
# Saída: True

print(resultado is not None)
# Saída: False