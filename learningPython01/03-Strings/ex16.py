# ==========================================
# EXEMPLO 1: Variáveis e dicionário base
# ==========================================

nome = "Guilherme"
idade = 28
profissao = "Programador"
linguagem = "Python"
saldo = 45.435

# Dicionário com dados que serão usados na interpolação com **dados.
dados = {"nome": "Guilherme", "idade": 28}


# ==========================================
# EXEMPLO 2: Estilo antigo com operador % (Old-style)
# ==========================================

# %s -> string | %d -> inteiro
# (Estilo legado, ainda encontrado em código antigo, mas não é o mais recomendado hoje.)
print("Nome: %s Idade: %d" % (nome, idade))
# Saída: Nome: Guilherme Idade: 28


# ==========================================
# EXEMPLO 3: Método .format()
# ==========================================

# Chaves vazias {} são preenchidas na ordem dos argumentos.
print("Nome: {} Idade: {}".format(nome, idade))
# Saída: Nome: Guilherme Idade: 28

# Chaves com índices {1} e {0} permitem escolher a ordem dos argumentos.
print("Nome: {1} Idade: {0}".format(idade, nome))
# Saída: Nome: Guilherme Idade: 28

# Podemos repetir o mesmo índice quantas vezes quisermos.
print("Nome: {1} Idade: {0} Nome: {1} {1}".format(idade, nome))
# Saída: Nome: Guilherme Idade: 28 Nome: Guilherme Guilherme

# Argumentos nomeados (keyword arguments): deixam o código mais legível.
print("Nome: {nome} Idade: {idade}".format(nome=nome, idade=idade))
# Saída: Nome: Guilherme Idade: 28

# Combinando argumentos nomeados e posicionais (respeitando a ordem dos posicionais).
print("Nome: {nome} Idade: {age} {nome} {nome} {age}".format(age=idade, nome=nome))
# Saída: Nome: Guilherme Idade: 28 Guilherme Guilherme 28

# Desempacotando um dicionário com **: as chaves viram argumentos nomeados.
# Como as chaves do dicionário são "nome" e "idade", elas batem com {nome} e {idade}.
print("Nome: {nome} Idade: {idade}".format(**dados))
# Saída: Nome: Guilherme Idade: 28


# ==========================================
# EXEMPLO 4: f-string (forma moderna e recomendada — Python 3.6+)
# ==========================================

# f-string: coloca-se 'f' antes das aspas e variáveis/expressões entre { }.
print(f"Nome: {nome} Idade: {idade}")
# Saída: Nome: Guilherme Idade: 28

# Dentro das chaves também podemos usar especificadores de formato.
# Aqui: {saldo:.2f} formata o número com 2 casas decimais.
print(f"Nome: {nome} Idade: {idade} Saldo: {saldo:.2f}")
# Saída: Nome: Guilherme Idade: 28 Saldo: 45.44
# (Obs.: .2f arredonda para 2 casas decimais; 45.435 -> 45.44)