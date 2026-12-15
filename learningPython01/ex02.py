# ==========================================
# EXEMPLO 1: Declaração tradicional de variáveis
# ==========================================

# Criamos a variável 'age' e guardamos o valor inteiro 23 nela.
age = 23

# Criamos a variável 'name' e guardamos a string (texto) 'Guilherme' nela.
name = 'Guilherme'

# O comando 'print' exibe informações na tela. 
# Usamos a f-string (colocando um 'f' antes das aspas) para conseguir 
# colocar o valor das variáveis diretamente dentro do texto usando chaves {}.
print(f'Meu nome é {name} e eu tenho {age} ano(s) de idade.')

# Saída no terminal:
# >>> Meu nome é Guilherme e eu tenho 23 ano(s) de idade.


# ==========================================
# EXEMPLO 2: Atribuição múltipla (Desempacotamento)
# ==========================================

# O Python permite que a gente atribua valores de uma tupla (23, 'Guilherme')
# para várias variáveis de uma só vez, na mesma ordem. 
# Ou seja: 'age' recebe 23 e 'name' recebe 'Guilherme'.
age, name = (23, 'Guilherme')

# O resultado do print é exatamente o mesmo, pois as variáveis 
# guardam os mesmos valores dos exemplos anteriores.
print(f'Meu nome é {name} e eu tenho {age} ano(s) de idade.')

# Saída no terminal:
# >>> Meu nome é Guilherme e eu tenho 23 ano(s) de idade.