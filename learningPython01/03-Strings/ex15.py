# ==========================================
# EXEMPLO 1: Manipulação de maiúsculas e minúsculas
# ==========================================

nome = "gUilherME"

# upper(): converte todos os caracteres para MAIÚSCULO.
print(nome.upper())
# Saída: GUILHERME

# lower(): converte todos os caracteres para minúsculo.
print(nome.lower())
# Saída: guilherme

# title(): converte a primeira letra de cada palavra para maiúscula
# e o restante para minúsculo.
print(nome.title())
# Saída: Guilherme


# ==========================================
# EXEMPLO 2: Removendo espaços em branco (strip)
# ==========================================

# A string possui espaços no início e no final.
texto = "  Olá mundo!  "

# Sem remover os espaços, eles aparecem colados nas pontas.
print(texto + ".")
# Saída: "  Olá mundo!  ."

# strip(): remove espaços em branco do INÍCIO e do FINAL da string.
print(texto.strip() + ".")
# Saída: "Olá mundo!."

# rstrip(): remove espaços apenas da DIREITA (right).
print(texto.rstrip() + ".")
# Saída: "  Olá mundo!."

# lstrip(): remove espaços apenas da ESQUERDA (left).
print(texto.lstrip() + ".")
# Saída: "Olá mundo!  ."


# ==========================================
# EXEMPLO 3: Centralização e preenchimento (center)
# ==========================================

menu = "Python"

# Concatenação simples com '#' nas pontas.
print("####" + menu + "####")
# Saída: ####Python####

# center(largura): centraliza a string em um espaço total da largura informada,
# preenchendo com espaços em branco por padrão.
print(menu.center(14))
# Saída: "    Python    " (4 espaços à esquerda, 4 à direita)

# center(largura, caractere): mesma ideia, mas usando um caractere específico
# para preencher as laterais.
print(menu.center(14, "#"))
# Saída: "####Python####"

# Também é possível usar o separador diretamente com o método join (ou manualmente):
print("P-y-t-h-o-n")


# ==========================================
# EXEMPLO 4: Iteração e junção de caracteres (for e join)
# ==========================================

# Percorrendo cada caractere da string com um laço for.
# O 'end="-"' substitui a quebra de linha padrão por um traço após cada letra.
for letra in menu:
    print(letra, end="-")
print()  # Apenas para quebrar a linha ao final
# Saída: P-y-t-h-o-n-

# join(iteravel): junta os elementos de uma sequência (como uma string)
# usando a string como separador entre cada caractere.
print("-".join(menu))
# Saída: P-y-t-h-o-n