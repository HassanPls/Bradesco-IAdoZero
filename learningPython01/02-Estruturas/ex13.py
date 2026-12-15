# ==========================================
# EXEMPLO 1: Condicional ternário (If Expression / Ternário)
# ==========================================

# Criamos as variáveis de saldo e valor de saque.
saldo = 2000
saque = 500

# O operador ternário permite escrever um 'if/else' em uma única linha.
# Sintaxe: valor_se_verdadeiro if condicao else valor_se_falso
# Aqui: se 'saldo >= saque' for True, 'status' recebe "Sucesso"; caso contrário, "Falha".
status = "Sucesso" if saldo >= saque else "Falha"

# Usamos f-string para exibir o resultado da operação.
print(f"{status} ao realizar o saque!")

# Saída no terminal:
# >>> Sucesso ao realizar o saque!


# ==========================================
# EXEMPLO 2: Estrutura condicional tradicional (if / else)
# ==========================================

# O código acima é exatamente equivalente a este bloco tradicional:
if saldo >= saque:
    status = "Sucesso"
else:
    status = "Falha"

print(f"{status} ao realizar o saque!")

# Saída no terminal:
# >>> Sucesso ao realizar o saque!


# ==========================================
# EXEMPLO 3: Estrutura condicional completa (if / elif / else)
# ==========================================

# Quando temos mais de duas possibilidades, usamos 'elif' (else if).
saldo = 1500
saque = 2000
limite = 500
conta_especial = False

if saldo >= saque:
    print("Saque realizado com sucesso!")
elif conta_especial and (saldo + limite) >= saque:
    print("Saque realizado utilizando o limite da conta especial!")
else:
    print("Saldo insuficiente para realizar o saque.")

# Saída no terminal:
# >>> Saldo insuficiente para realizar o saque.


# ==========================================
# EXEMPLO 4: Condicionais aninhadas (if dentro de if)
# ==========================================

# Podemos colocar um 'if' dentro de outro para verificar múltiplas condições em etapas.
maior_idade = True
possui_habilitacao = False

if maior_idade:
    if possui_habilitacao:
        print("Pode dirigir.")
    else:
        print("Maior de idade, mas não possui habilitação.")
else:
    print("Menor de idade, não pode dirigir.")

# Saída no terminal:
# >>> Maior de idade, mas não possui habilitação.


# ==========================================
# EXEMPLO 5: Estrutura condicional de múltiplos casos (match / case)
# ==========================================

# A partir do Python 3.10, temos o 'match/case' (semelhante ao switch/case de outras linguagens).
opcao = 2

match opcao:
    case 1:
        print("Saldo")
    case 2:
        print("Extrato")
    case 3:
        print("Saque")
    case _:
        # O underscore (_) funciona como o 'else' (caso padrão).
        print("Opção inválida")

# Saída no terminal:
# >>> Extrato