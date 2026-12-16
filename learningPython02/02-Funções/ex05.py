# ==========================================
# 00. Primeira função (definição e chamada)
# ==========================================

# A palavra-chave 'def' define uma função.
# 'imprimir_saudacao' é o nome da função.
def imprimir_saudacao():
    # Todo o código indentado abaixo pertence ao corpo da função.
    print("Olá! Bem-vindo ao estudo de funções em Python.")

# Para executar a função, precisamos CHAMÁ-LA pelo nome seguido de parênteses.
# Se apenas definirmos e não chamarmos, nada acontece.
imprimir_saudacao()
# Saída: Olá! Bem-vindo ao estudo de funções em Python.


# Função com parâmetros (recebe dados para trabalhar).
# 'nome' é um parâmetro; ao chamar a função, passamos um argumento para ele.
def saudar(nome):
    print(f"Olá, {nome}! Tudo bem?")

saudar("Guilherme")
# Saída: Olá, Guilherme! Tudo bem?

saudar("Giovanna")
# Saída: Olá, Giovanna! Tudo bem?


# ==========================================
# 01. Retorno da função (return)
# ==========================================

# Função que recebe dois números e RETORNA a soma.
# 'return' encerra a execução da função e devolve um valor para quem a chamou.
def somar(a, b):
    return a + b

# O valor retornado pode ser guardado em uma variável.
resultado = somar(10, 5)
print(resultado)
# Saída: 15

# Ou usado diretamente em uma expressão/print:
print(somar(2, 3) * 10)
# Saída: 50


# Diferença importante: função que NÃO tem return retorna None implicitamente.
def sem_retorno():
    print("Só imprimo, não retorno nada.")

valor = sem_retorno()
# Saída: Só imprimo, não retorno nada.
print(valor)
# Saída: None


# Uma função pode ter múltiplos 'return', mas apenas o primeiro executado será usado.
def verificar_par(numero):
    if numero % 2 == 0:
        return "Par"
    return "Ímpar"

print(verificar_par(4))
# Saída: Par

print(verificar_par(7))
# Saída: Ímpar

# Uma função também pode retornar múltiplos valores (na verdade, retorna uma tupla).
def min_max(lista):
    return min(lista), max(lista)

menor, maior = min_max([3, 1, 7, 5])
print(menor, maior)
# Saída: 1 7


# ==========================================
# 02. Argumentos nomeados (keyword arguments)
# ==========================================

# Ao chamar uma função, podemos passar os argumentos por POSIÇÃO ou por NOME.
def exibir_dados(nome, idade, cidade):
    print(f"Nome: {nome} | Idade: {idade} | Cidade: {cidade}")

# Passagem posicional (a ordem importa):
exibir_dados("Guilherme", 28, "São Paulo")
# Saída: Nome: Guilherme | Idade: 28 | Cidade: São Paulo

# Passagem nomeada (a ordem NÃO importa, pois usamos o nome do parâmetro):
exibir_dados(cidade="Rio de Janeiro", nome="Giovanna", idade=27)
# Saída: Nome: Giovanna | Idade: 27 | Cidade: Rio de Janeiro

# Também é possível misturar posicional e nomeado,
# MAS os nomeados devem vir SEMPRE depois dos posicionais:
exibir_dados("Chappie", cidade="Curitiba", idade=5)
# Saída: Nome: Chappie | Idade: 5 | Cidade: Curitiba

# Erro comum (não execute): posicional depois de nomeado gera SyntaxError:
# exibir_dados(nome="Chappie", 5, "Curitiba")


# Valores padrão (default) em parâmetros:
# Se o argumento não for passado, o valor padrão é usado.
def exibir_dados_com_padrao(nome, idade=18, cidade="Não informada"):
    print(f"Nome: {nome} | Idade: {idade} | Cidade: {cidade}")

exibir_dados_com_padrao("Ana")
# Saída: Nome: Ana | Idade: 18 | Cidade: Não informada

exibir_dados_com_padrao("Ana", 30)
# Saída: Nome: Ana | Idade: 30 | Cidade: Não informada

exibir_dados_com_padrao("Ana", cidade="Belo Horizonte")
# Saída: Nome: Ana | Idade: 18 | Cidade: Belo Horizonte


# ==========================================
# 03. *args e **kwargs (argumentos flexíveis)
# ==========================================

# *args: permite receber um número VARIÁVEL de argumentos POSICIONAIS.
# Dentro da função, 'args' é uma TUPLA com todos os valores passados.
def somar_tudo(*args):
    print(f"Recebi {len(args)} valores: {args}")
    return sum(args)

print(somar_tudo(1, 2, 3))
# Saída: Recebi 3 valores: (1, 2, 3)
#         6

print(somar_tudo(10, 20, 30, 40, 50))
# Saída: Recebi 5 valores: (10, 20, 30, 40, 50)
#         150

print(somar_tudo())
# Saída: Recebi 0 valores: ()
#         0


# **kwargs: permite receber um número VARIÁVEL de argumentos NOMEADOS.
# Dentro da função, 'kwargs' é um DICIONÁRIO com os pares nome: valor.
def exibir_info(**kwargs):
    print(f"Recebi {len(kwargs)} argumentos nomeados:")
    for chave, valor in kwargs.items():
        print(f"  {chave} = {valor}")

exibir_info(nome="Guilherme", idade=28, cidade="São Paulo")
# Saída:
# Recebi 3 argumentos nomeados:
#   nome = Guilherme
#   idade = 28
#   cidade = São Paulo

exibir_info(curso="Python", nivel="Iniciante")
# Saída:
# Recebi 2 argumentos nomeados:
#   curso = Python
#   nivel = Iniciante


# Combinando argumentos normais, *args e **kwargs na mesma função:
# A ordem obrigatória na definição é: (posicionais, *args, padrão, **kwargs).
def funcao_completa(obrigatorio, *args, padrao="valor_padrao", **kwargs):
    print(f"Obrigatório: {obrigatorio}")
    print(f"*args: {args}")
    print(f"padrão: {padrao}")
    print(f"**kwargs: {kwargs}")

funcao_completa("fixo", 1, 2, 3, padrao="custom", nome="Gui", idade=28)
# Saída:
# Obrigatório: fixo
# *args: (1, 2, 3)
# padrão: custom
# **kwargs: {'nome': 'Gui', 'idade': 28}


# Também é possível DESEMPACOTAR coleções ao chamar a função (usando * e **):
def somar(a, b, c):
    return a + b + c

numeros = [1, 2, 3]
print(somar(*numeros))
# Saída: 6

dados = {"a": 10, "b": 20, "c": 30}
print(somar(**dados))
# Saída: 60