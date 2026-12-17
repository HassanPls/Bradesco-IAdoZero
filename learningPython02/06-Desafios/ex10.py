def consultar_limite(clientes, codigo):
    if codigo in clientes:
        return f"limite {clientes[codigo]}"
    return "cliente nao encontrado"


clientes = {}

for _ in range(3):
    entrada = input().strip().split()
    codigo = entrada[0]
    limite = int(entrada[1])

    clientes[codigo] = limite

codigo_consultado = input().strip()

print(consultar_limite(clientes, codigo_consultado))