# ==========================================
# EXEMPLO 1: Explorando um objeto com dir()
# ==========================================

# Criamos uma string simples e guardamos na variável 'texto'.
texto = 'Guilherme'

# dir() recebe um objeto e devolve uma lista com todos os nomes
# de atributos e métodos que esse objeto possui.
# No caso de uma string, aparecem métodos como 'upper', 'lower', 'split', etc.
print(dir(texto))

# Saída no terminal (resumida):
# >>> ['__add__', '__class__', ..., 'capitalize', 'casefold', 'center',
#      ..., 'lower', 'lstrip', 'replace', 'split', 'strip', 'upper', ...]


# Também podemos usar dir() em tipos (classes), não só em variáveis.
# Aqui listamos tudo que existe dentro do tipo 'int' (inteiro).
print(dir(int))

# Saída no terminal (resumida):
# >>> ['__abs__', '__add__', ..., 'bit_length', 'from_bytes', 'to_bytes', ...]


# E em módulos também funciona! Vamos listar o conteúdo do módulo 'math'.
import math

print(dir(math))

# Saída no terminal (resumida):
# >>> ['__doc__', '__loader__', ..., 'ceil', 'cos', 'floor', 'pi', 'sqrt', ...]

# ==========================================
# EXEMPLO 2: Consultando a documentação com help()
# ==========================================

# help() sem argumentos abre um modo interativo de ajuda.
# (Evitamos chamar sem argumentos em scripts para não travar o terminal.)
# help()

# Passando uma string qualquer, o help() mostra a documentação
# do TIPO 'str' (todos os métodos e o que eles fazem).
help(str)

# Saída no terminal (resumida):
# >>> Help on class str in module builtins:
# >>> class str(object)
# >>>  |  str(object='') -> str
# >>>  |  ...
# >>>  |  Methods defined here:
# >>>  |  capitalize(self, /)
# >>>  |      Return a capitalized version of the string.
# >>>  |  ...


# Podemos pedir ajuda de um método específico também.
# Aqui vemos o que o método .upper() faz.
help(str.upper)

# Saída no terminal:
# >>> Help on method_descriptor:
# >>> upper(self, /)
# >>>     Return a copy of the string converted to uppercase.


# Também funciona para módulos. Vamos ver a docstring do módulo 'math'.
import math

help(math)

# Saída no terminal (resumida):
# >>> Help on module math:
# >>> NAME
# >>>     math
# >>> DESCRIPTION
# >>>     This module provides access to the mathematical functions
# >>>     defined by the C standard.
# >>> ...


# E para funções específicas do módulo, como math.sqrt.
help(math.sqrt)

# Saída no terminal:
# >>> Help on built-in function sqrt in module math:
# >>> sqrt(x, /)
# >>>     Return the square root of x.