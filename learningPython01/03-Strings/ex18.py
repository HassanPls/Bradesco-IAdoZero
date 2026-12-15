# ==========================================
# EXEMPLO 1: Strings múltiplas linhas (três aspas)
# ==========================================

# Criamos uma variável com um nome.
nome = "Guilherme"

# Usando três aspas simples (''' ou """), podemos escrever um texto
# que ocupa várias linhas sem precisar usar o caractere '\n' em cada quebra.
# O prefixo 'f' transforma a string em uma f-string, permitindo interpolar variáveis com { }.
mensagem = f'''
    Olá meu nome é {nome},
  Eu estou aprendendo Python.
      Essa mensagem tem diferentes recuos.
'''

# Ao imprimir, todas as quebras de linha e os espaços (recuos/indentação)
# digitados dentro das três aspas são preservados exatamente como escritos.
print(mensagem)

# Saída no terminal:
# >>>
#     Olá meu nome é Guilherme,
#   Eu estou aprendendo Python.
#       Essa mensagem tem diferentes recuos.


# ==========================================
# EXEMPLO 2: Comparação com quebras de linha explícitas (\n)
# ==========================================

# A mesma mensagem usando uma string comum com '\n' para quebrar linhas.
# Perceba que fica mais difícil de ler e manter quando o texto é longo.
mensagem_2 = (
    f"\n    Olá meu nome é {nome},\n"
    f"  Eu estou aprendendo Python.\n"
    f"      Essa mensagem tem diferentes recuos.\n"
)
print(mensagem_2)

# Saída no terminal: exatamente a mesma do Exemplo 1.


# ==========================================
# EXEMPLO 3: Boa prática — usando textwrap.dedent
# ==========================================

# Quando o texto com três aspas está dentro de uma função ou bloco indentado,
# a indentação do código acaba aparecendo no texto. Para evitar isso,
# podemos usar 'textwrap.dedent', que remove a indentação comum das linhas.
import textwrap

def gerar_mensagem(nome):
    texto = f"""
        Olá meu nome é {nome},
        Eu estou aprendendo Python.
        Essa mensagem tem diferentes recuos.
    """
    # dedent remove os espaços em comum no início de cada linha.
    # strip() remove a quebra de linha extra no início e no final.
    return textwrap.dedent(texto).strip()

print(gerar_mensagem("Guilherme"))

# Saída no terminal:
# >>> Olá meu nome é Guilherme,
# >>> Eu estou aprendendo Python.
# >>> Essa mensagem tem diferentes recuos.