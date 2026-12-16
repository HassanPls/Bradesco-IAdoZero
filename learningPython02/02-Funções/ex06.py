# ==========================================
# 04. Parâmetros somente por posição (/)
# ==========================================

# O símbolo '/' na definição da função força que todos os parâmetros
# ANTES dele sejam passados apenas por POSIÇÃO (não podem ser nomeados).
def criar_carro(modelo, ano, /, motor, combustivel):
    print(f"Modelo: {modelo} | Ano: {ano} | Motor: {motor} | Combustível: {combustivel}")

# Chamada correta (posicionais + nomeados após o /):
criar_carro("Ferrari", 2020, motor="V8", combustivel="Gasolina")
# Saída: Modelo: Ferrari | Ano: 2020 | Motor: V8 | Combustível: Gasolina

# Erro comum (não execute): tentar nomear um parâmetro antes do '/'
# criar_carro(modelo="Ferrari", ano=2020, motor="V8", combustivel="Gasolina")
# -> TypeError: criar_carro() got some positional-only arguments passed as keyword arguments


# ==========================================
# 05. Parâmetros somente por nome (*)
# ==========================================

# O símbolo '*' na definição força que todos os parâmetros
# DEPOIS dele sejam passados apenas por NOME (keyword-only).
def criar_carro_nome(*, modelo, ano, motor, combustivel):
    print(f"Modelo: {modelo} | Ano: {ano} | Motor: {motor} | Combustível: {combustivel}")

# Chamada correta (todos nomeados):
criar_carro_nome(modelo="Ferrari", ano=2020, motor="V8", combustivel="Gasolina")
# Saída: Modelo: Ferrari | Ano: 2020 | Motor: V8 | Combustível: Gasolina

# Erro comum (não execute): passar por posição
# criar_carro_nome("Ferrari", 2020, "V8", "Gasolina")
# -> TypeError: criar_carro_nome() takes 0 positional arguments but 4 were given


# Combinando posicional (/), nomeado (*) e padrão na mesma função:
def configurar(host, porta, /, *, timeout=30, ssl=False):
    print(f"Host: {host}:{porta} | timeout={timeout} | ssl={ssl}")

configurar("localhost", 8080, timeout=60, ssl=True)
# Saída: Host: localhost:8080 | timeout=60 | ssl=True


# ==========================================
# 06. Objetos de primeira classe (First-class objects)
# ==========================================

# Em Python, funções são objetos como qualquer outro (int, str, list...).
# Isso significa que podemos:
#   - atribuir funções a variáveis;
#   - passar funções como argumento para outras funções;
#   - retornar funções de dentro de outras funções;
#   - armazenar funções em estruturas de dados (listas, dicionários).

def somar(a, b):
    return a + b

def multiplicar(a, b):
    return a * b

# 1) Atribuindo uma função a uma variável:
operacao = somar
print(operacao(2, 3))
# Saída: 5

# 2) Passando uma função como argumento (higher-order function):
def calcular(a, b, funcao):
    return funcao(a, b)

print(calcular(4, 5, somar))
# Saída: 9

print(calcular(4, 5, multiplicar))
# Saída: 20

# 3) Retornando uma função de outra função:
def escolher_operacao(tipo):
    if tipo == "soma":
        return somar
    return multiplicar

minha_operacao = escolher_operacao("soma")
print(minha_operacao(10, 20))
# Saída: 30

# 4) Armazenando funções em um dicionário (padrão muito usado):
operacoes = {
    "soma": somar,
    "multiplicacao": multiplicar,
}

print(operacoes["multiplicacao"](3, 4))
# Saída: 12


# ==========================================
# 07. Escopo local e global (local vs global)
# ==========================================

# O ESCOPO define onde uma variável é visível/acessível.
# - Variável LOCAL: criada dentro de uma função, só existe ali dentro.
# - Variável GLOBAL: criada fora de funções, visível em todo o módulo.

# Variável global:
nome_global = "Guilherme"

def mostrar_global():
    # Funções conseguem LER variáveis globais sem problema.
    print(nome_global)

mostrar_global()
# Saída: Guilherme


def criar_local():
    # Variável local: existe apenas dentro desta função.
    nome_local = "Giovanna"
    print(nome_local)

criar_local()
# Saída: Giovanna

# Erro comum (não execute): tentar acessar variável local fora da função
# print(nome_local)
# -> NameError: name 'nome_local' is not defined


# 7.1) Modificando uma variável global dentro da função (palavra-chave 'global'):
contador = 0

def incrementar():
    global contador  # informa que vamos usar/modificar a variável global
    contador += 1

incrementar()
incrementar()
print(contador)
# Saída: 2

# Obs.: o uso de 'global' é geralmente desencorajado (dificulta testes e manutenção).
# Prefira passar valores como parâmetros e retornar resultados.


# 7.2) Escopo de funções aninhadas (nonlocal):
def externa():
    numero = 10

    def interna():
        nonlocal numero  # refere-se à variável 'numero' da função externa
        numero += 5
        print(f"Dentro da interna: {numero}")

    interna()
    print(f"Dentro da externa: {numero}")

externa()
# Saída:
# Dentro da interna: 15
# Dentro da externa: 15


# 7.3) Boa prática: usar parâmetros e return em vez de 'global'
def incrementar_bem_feito(valor):
    return valor + 1

contador = 0
contador = incrementar_bem_feito(contador)
contador = incrementar_bem_feito(contador)
print(contador)
# Saída: 2

# A regra LEGB (ordem de busca de variáveis):
#   L -> Local (dentro da função atual)
#   E -> Enclosing (função externa, em funções aninhadas)
#   G -> Global (nível do módulo)
#   B -> Built-in (nomes embutidos do Python: print, len, etc.)