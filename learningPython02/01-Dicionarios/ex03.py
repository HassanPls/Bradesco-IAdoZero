# ==========================================
# EXEMPLO 1: Estrutura básica de um dicionário
# ==========================================

# Um dicionário armazena dados no formato 'chave: valor'.
# Aqui temos um dicionário de contatos, onde:
#   - A CHAVE é o e-mail (string).
#   - O VALOR é outro dicionário contendo nome e telefone.
contatos = {
    "guilherme@gmail.com": {"nome": "Guilherme", "telefone": "3333-2221"},
    "giovanna@gmail.com": {"nome": "Giovanna", "telefone": "3443-2121"},
    "chappie@gmail.com": {"nome": "Chappie", "telefone": "3344-9871"},
    "melaine@gmail.com": {"nome": "Melaine", "telefone": "3333-7766"},
}


# ==========================================
# EXEMPLO 2: Percorrendo as CHAVES com for
# ==========================================

# Ao iterar diretamente sobre um dicionário com 'for chave in contatos:',
# o Python percorre apenas as CHAVES (os e-mails).
# Para acessar o valor correspondente, usamos contatos[chave].
for chave in contatos:
    print(chave, contatos[chave])

# Saída no terminal:
# >>> guilherme@gmail.com {'nome': 'Guilherme', 'telefone': '3333-2221'}
# >>> giovanna@gmail.com {'nome': 'Giovanna', 'telefone': '3443-2121'}
# >>> chappie@gmail.com {'nome': 'Chappie', 'telefone': '3344-9871'}
# >>> melaine@gmail.com {'nome': 'Melaine', 'telefone': '3333-7766'}


# ==========================================
# EXEMPLO 3: Percorrendo CHAVE e VALOR com .items()
# ==========================================

# O método .items() retorna pares (chave, valor), permitindo desempacotar
# em duas variáveis dentro do for: 'chave' e 'valor'.
# É a forma mais idiomática e legível de percorrer um dicionário.
for chave, valor in contatos.items():
    print(chave, valor)

# Saída no terminal: exatamente a mesma do Exemplo 2.
# >>> guilherme@gmail.com {'nome': 'Guilherme', 'telefone': '3333-2221'}
# >>> giovanna@gmail.com {'nome': 'Giovanna', 'telefone': '3443-2121'}
# >>> chappie@gmail.com {'nome': 'Chappie', 'telefone': '3344-9871'}
# >>> melaine@gmail.com {'nome': 'Melaine', 'telefone': '3333-7766'}


# ==========================================
# EXEMPLO 4: Métodos úteis de dicionário (complemento)
# ==========================================

# keys(): retorna apenas as chaves.
print(contatos.keys())
# Saída: dict_keys(['guilherme@gmail.com', 'giovanna@gmail.com', ...])

# values(): retorna apenas os valores.
print(contatos.values())
# Saída: dict_values([{'nome': 'Guilherme', ...}, ...])

# get(chave): acessa um valor de forma segura (retorna None se não existir,
# em vez de gerar KeyError).
print(contatos.get("guilherme@gmail.com"))
# Saída: {'nome': 'Guilherme', 'telefone': '3333-2221'}

print(contatos.get("inexistente@gmail.com"))
# Saída: None

# Também podemos passar um valor padrão para o get():
print(contatos.get("inexistente@gmail.com", "Contato não encontrado"))
# Saída: Contato não encontrado

# Acessando um dado específico dentro do dicionário aninhado:
print(contatos["giovanna@gmail.com"]["telefone"])
# Saída: 3443-2121