# ==========================================
# DICIONÁRIO BASE PARA OS EXEMPLOS
# ==========================================
contatos = {
    "guilherme@gmail.com": {"nome": "Guilherme", "telefone": "3333-2221"},
    "giovanna@gmail.com": {"nome": "Giovanna", "telefone": "3443-2121"},
    "chappie@gmail.com": {"nome": "Chappie", "telefone": "3344-9871"},
}


# ==========================================
# 04. clear() — remove TODOS os itens do dicionário
# ==========================================
# Altera o dicionário in place, deixando-o vazio {}.
copia_clear = contatos.copy()
copia_clear.clear()
print(copia_clear)
# Saída: {}


# ==========================================
# 05. copy() — cria uma cópia RASA (shallow copy)
# ==========================================
# Útil para modificar uma cópia sem afetar o original.
copia = contatos.copy()
copia["novo@email.com"] = {"nome": "Novo", "telefone": "9999-0000"}

print(contatos.keys())
# Saída: dict_keys(['guilherme@gmail.com', 'giovanna@gmail.com', 'chappie@gmail.com'])

print(copia.keys())
# Saída: dict_keys(['guilherme@gmail.com', 'giovanna@gmail.com', 'chappie@gmail.com', 'novo@email.com'])


# ==========================================
# 06. fromkeys() — cria um dicionário a partir de uma sequência de chaves
# ==========================================
# Todas as chaves recebem o mesmo valor padrão (None se não informado).
chaves = ["nome", "idade", "cidade"]

dicionario_vazio = dict.fromkeys(chaves)
print(dicionario_vazio)
# Saída: {'nome': None, 'idade': None, 'cidade': None}

dicionario_padrao = dict.fromkeys(chaves, "não informado")
print(dicionario_padrao)
# Saída: {'nome': 'não informado', 'idade': 'não informado', 'cidade': 'não informado'}


# ==========================================
# 07. get() — acessa um valor de forma SEGURA (sem gerar KeyError)
# ==========================================
print(contatos.get("guilherme@gmail.com"))
# Saída: {'nome': 'Guilherme', 'telefone': '3333-2221'}

# Se a chave não existir, retorna None por padrão (em vez de erro).
print(contatos.get("inexistente@gmail.com"))
# Saída: None

# Podemos passar um valor padrão como segundo argumento:
print(contatos.get("inexistente@gmail.com", "Contato não encontrado"))
# Saída: Contato não encontrado


# ==========================================
# 08. items() — retorna pares (chave, valor)
# ==========================================
# Ideal para percorrer o dicionário com chave e valor ao mesmo tempo.
for chave, valor in contatos.items():
    print(chave, valor)

# Saída no terminal:
# >>> guilherme@gmail.com {'nome': 'Guilherme', 'telefone': '3333-2221'}
# >>> giovanna@gmail.com {'nome': 'Giovanna', 'telefone': '3443-2121'}
# >>> chappie@gmail.com {'nome': 'Chappie', 'telefone': '3344-9871'}


# ==========================================
# 09. keys() — retorna apenas as CHAVES
# ==========================================
print(contatos.keys())
# Saída: dict_keys(['guilherme@gmail.com', 'giovanna@gmail.com', 'chappie@gmail.com'])

# É possível converter para lista, se precisar:
print(list(contatos.keys()))
# Saída: ['guilherme@gmail.com', 'giovanna@gmail.com', 'chappie@gmail.com']


# ==========================================
# 10. pop() — remove uma chave e retorna o valor associado
# ==========================================
copia_pop = contatos.copy()

removido = copia_pop.pop("chappie@gmail.com")
print(removido)
# Saída: {'nome': 'Chappie', 'telefone': '3344-9871'}

print(copia_pop.keys())
# Saída: dict_keys(['guilherme@gmail.com', 'giovanna@gmail.com'])

# Se a chave não existir, gera KeyError (a menos que passe um padrão):
print(copia_pop.pop("inexistente@gmail.com", "Não encontrado"))
# Saída: Não encontrado


# ==========================================
# 11. popitem() — remove e retorna o ÚLTIMO par (chave, valor) inserido
# ==========================================
copia_popitem = contatos.copy()

ultimo_item = copia_popitem.popitem()
print(ultimo_item)
# Saída: ('chappie@gmail.com', {'nome': 'Chappie', 'telefone': '3344-9871'})

print(copia_popitem.keys())
# Saída: dict_keys(['guilherme@gmail.com', 'giovanna@gmail.com'])

# Obs.: em versões antigas do Python (antes da 3.7) removia um item arbitrário.
# A partir do Python 3.7+, a ordem de inserção é garantida, então remove o último.


# ==========================================
# 12. setdefault() — retorna o valor da chave; se não existir, cria com valor padrão
# ==========================================
copia_setdefault = contatos.copy()

# Chave já existe: retorna o valor atual e NÃO altera nada.
valor_existente = copia_setdefault.setdefault("guilherme@gmail.com", {"nome": "Outro"})
print(valor_existente)
# Saída: {'nome': 'Guilherme', 'telefone': '3333-2221'}

# Chave não existe: cria a chave com o valor padrão e retorna esse valor.
novo_valor = copia_setdefault.setdefault("novo@gmail.com", {"nome": "Novo", "telefone": "0000-0000"})
print(novo_valor)
# Saída: {'nome': 'Novo', 'telefone': '0000-0000'}

print(copia_setdefault.keys())
# Saída: dict_keys(['guilherme@gmail.com', 'giovanna@gmail.com', 'chappie@gmail.com', 'novo@gmail.com'])


# ==========================================
# 13. update() — atualiza o dicionário com itens de outro dicionário/iterável
# ==========================================
copia_update = contatos.copy()

# Atualizando um valor existente e adicionando um novo:
copia_update.update({
    "guilherme@gmail.com": {"nome": "Guilherme", "telefone": "9999-9999"},
    "novo@gmail.com": {"nome": "Novo", "telefone": "8888-8888"}
})

print(copia_update["guilherme@gmail.com"])
# Saída: {'nome': 'Guilherme', 'telefone': '9999-9999'}

print(copia_update.get("novo@gmail.com"))
# Saída: {'nome': 'Novo', 'telefone': '8888-8888'}


# ==========================================
# 14. values() — retorna apenas os VALORES
# ==========================================
print(contatos.values())
# Saída: dict_values([{'nome': 'Guilherme', 'telefone': '3333-2221'}, {'nome': 'Giovanna', 'telefone': '3443-2121'}, {'nome': 'Chappie', 'telefone': '3344-9871'}])

# Convertendo para lista:
print(list(contatos.values()))
# Saída: [{'nome': 'Guilherme', ...}, {'nome': 'Giovanna', ...}, {'nome': 'Chappie', ...}]


# ==========================================
# 15. Operador 'in' — verifica se uma CHAVE existe no dicionário
# ==========================================
# Por padrão, 'in' verifica as CHAVES (não os valores).
print("guilherme@gmail.com" in contatos)
# Saída: True

print("inexistente@gmail.com" in contatos)
# Saída: False

# Para verificar se um valor existe, use .values():
print({"nome": "Guilherme", "telefone": "3333-2221"} in contatos.values())
# Saída: True


# ==========================================
# 16. Comando 'del' — remove uma chave (ou o dicionário inteiro)
# ==========================================
copia_del = contatos.copy()

# Remove uma chave específica:
del copia_del["chappie@gmail.com"]
print(copia_del.keys())
# Saída: dict_keys(['guilherme@gmail.com', 'giovanna@gmail.com'])

# Se a chave não existir, gera KeyError:
# del copia_del["inexistente@gmail.com"]  # -> KeyError

# Também é possível deletar o dicionário inteiro da memória:
# del copia_del
# print(copia_del)  # -> NameError: name 'copia_del' is not defined