#!/usr/bin/env python3
"""Cadastro de produtos"""
__version__ = "0.1.0"

client = {"nome": "João", "sobrenome": "Silva", "idade": 30}

# o dicionário tem a hash table, ou seja, a chave é única e tem um valor associado a ela, por isso que printar o i sempre trará a chave, e o client[i] trará o valor associado a essa chave.
# hash table é uma estrutura de dados que associa chaves a valores, permitindo acesso rápido aos valores com base nas chaves. Em um dicionário Python, as chaves são únicas e cada chave tem um valor associado a ela. Quando iteramos sobre um dicionário, estamos iterando sobre suas chaves, e podemos acessar os valores usando essas chaves.
# "nome" in client => True
for i in client:
    print(f"{i}: {client[i]}")

print("*" * 20)

for key, value in client.items():
    print(f"{key}: {value}")

for key, value in client.items():
    if key == "sobrenome":
        value=value.upper()
    print(value)

# adicionando item no dicionario
client["email"] = "teste@gmail.com"

print(client)

# removendo item do dicionário
del client["email"]
print()
print(client)

# juntanso dicionários
client2 = {"pais": "Brasil"}

# atualizando o dicionário client com os itens do dicionário client2
client.update(client2)
print()
print(client)

print()

# juntando dicionários usando o operador de união (disponível a partir do Python 3.9)
final = {**client, **client2}

print(final)

# =====================================================

