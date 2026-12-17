def consultar_limite(clientes, codigo):
    if codigo in clientes:
        return clientes[codigo]
    return "cliente nao encontrado"


clientes = {}

for _ in range(3):
    codigo, limite_texto = input().strip().split()
    limite = int(limite_texto)

    clientes[codigo] = limite

codigo_consulta = input().strip()
resultado = consultar_limite(clientes, codigo_consulta)

print(resultado)