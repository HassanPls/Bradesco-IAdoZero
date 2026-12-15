# ==========================================
# EXEMPLO 1: Declaração e reatribuição de variáveis
# ==========================================

# Criamos a variável 'nome' e guardamos a string (texto) "Guilherme" nela.
nome = "Guilherme"

# Criamos a variável 'idade' e guardamos o valor inteiro 28 nela.
idade = 28

# O comando 'print' exibe informações na tela.
# Usamos a f-string (colocando um 'f' antes das aspas) para conseguir
# colocar o valor das variáveis diretamente dentro do texto usando chaves {}.
print(f"Meu nome é {nome} e eu tenho {idade} ano(s) de idade.")

# Saída no terminal:
# >>> Meu nome é Guilherme e eu tenho 28 ano(s) de idade.


# ==========================================
# EXEMPLO 2: Atribuição múltipla (Desempacotamento)
# ==========================================

# O Python permite atribuir valores de uma tupla para várias variáveis
# de uma só vez, na mesma ordem. Não é obrigatório usar parênteses.
# Ou seja: 'nome' recebe "Giovanna" e 'idade' recebe 27.
nome, idade = "Giovanna", 27

# Note que as variáveis foram reatribuídas (sobrescritas) com novos valores.
print(nome, idade)

# Saída no terminal:
# >>> Giovanna 27

# Usando f-string para manter a frase completa:
print(f"Meu nome é {nome} e eu tenho {idade} ano(s) de idade.")

# Saída no terminal:
# >>> Meu nome é Giovanna e eu tenho 27 ano(s) de idade.


# ==========================================
# EXEMPLO 3: Convenções de nomenclatura (snake_case e CONSTANTES)
# ==========================================

# Variáveis comuns usam o padrão 'snake_case' (tudo minúsculo, palavras separadas por '_').
limite_saque_diario = 1000
print(limite_saque_diario)

# Saída no terminal:
# >>> 1000

# Valores que não mudam (constantes) são escritos em UPPER_CASE (tudo maiúsculo).
# Obs.: o Python não impede a alteração, mas essa é a convenção da comunidade
# para indicar que o valor deve ser tratado como constante.
BRAZILIAN_STATES = ["SP", "RJ", "SC", "RS"]
print(BRAZILIAN_STATES)

# Saída no terminal:
# >>> ['SP', 'RJ', 'SC', 'RS']