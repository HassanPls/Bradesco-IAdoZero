# ==========================================
# EXEMPLO 1: Funções, indentação e blocos de código
# ==========================================

# Em Python, a indentação (os espaços no início da linha) NÃO é apenas estética:
# ela define quais comandos pertencem a um bloco de código (como o corpo de uma função ou de um 'if').
# O padrão recomendado (PEP 8) é usar 4 espaços por nível de indentação.

def sacar(valor):
    # Todo o código indentado abaixo pertence à função 'sacar'.
    # ATENÇÃO: 'saldo' criado aqui é uma variável LOCAL (existe só dentro da função).
    saldo = 500

    # O bloco 'if' cria um novo nível de indentação.
    if saldo >= valor:
        # Estes dois prints só executam se a condição 'saldo >= valor' for True.
        # Eles estão dentro do bloco do 'if' (8 espaços de indentação).
        print("valor sacado!")
        print("retire o seu dinheiro na boca do caixa.")

    # Este print está de volta ao nível da função (4 espaços), fora do 'if'.
    # Ou seja, ele SEMPRE executa, independentemente da condição.
    print("Obrigado por ser nosso cliente, tenha um bom dia!")


def depositar(valor):
    # Novamente, 'saldo' é uma variável LOCAL desta função.
    saldo = 500
    saldo += valor
    # (Observação: como 'saldo' é local e não é retornado, essa alteração
    # não afeta nada fora da função — é só um exemplo didático de bloco.)


# Chamando a função 'sacar' passando o valor 1000.
# Como saldo (500) >= valor (1000) é False, o bloco do 'if' NÃO executa.
# Apenas o print final da função aparece.
sacar(1000)

# Saída no terminal:
# >>> Obrigado por ser nosso cliente, tenha um bom dia!


# ==========================================
# EXEMPLO 2: Testando o caminho em que o 'if' é True
# ==========================================

# Agora passamos um valor menor que o saldo (500).
sacar(200)

# Saída no terminal:
# >>> valor sacado!
# >>> retire o seu dinheiro na boca do caixa.
# >>> Obrigado por ser nosso cliente, tenha um bom dia!