colors = []  # forma preferida
# ou
colors = list()

#Adicionando elementos ao final da lista
colors.append("green")

#Adicionando elementos ao inicio da lista
colors.insert(0, "red")

#Adicionando em uma posição especifica
colors.insert(2, "blue")

#Obtendo o tamanho da lista
len(colors)

#Acessando elementos via indice
button_color = colors[0]

#Desempacotamento (igual as tuplas)
red, green, blue = colors

#E também é possível já iniciar uma lista com valores.
colors = ["red", "green", "blue"]
colors[0]

#Podemos somar 2 listas (criando uma nova lista como resultado)
nova_lista = colors + ["yellow"]
print(nova_lista)

#E podemos extender uma lista in-place
colors.extend(["purple"])
print(colors)

#Ou usando um operador de acréscimo
colors += ["purple"]
print(colors)

#Remover elementos
colors.remove("purple")
# ou
colors.pop()

#Contar elementos
colors.count("green")