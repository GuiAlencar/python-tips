# Teoria dos conjuntos

# c1 = set("banana")

# print(c1) # aqui a ordem dos elementos não é garantida, e os elementos repetidos são eliminados

conjunto_a = set([1, 2, 3, 4, 5])
conjunto_b = set([4, 5, 6, 7, 8])
# União
conjunto_uniao = conjunto_a | conjunto_b
print("União:", conjunto_uniao)

# Interseção
conjunto_intersecao = conjunto_a & conjunto_b
print("Interseção:", conjunto_intersecao)

# Diferença
conjunto_diferenca = conjunto_a - conjunto_b
print("Diferença:", conjunto_diferenca)

# Diferença simétrica
conjunto_diferenca_simetrica = conjunto_a ^ conjunto_b
print("Diferença Simétrica:", conjunto_diferenca_simetrica)