
#!/usr/bin/env python3

# int_num = int(input("Digite um número para ver a tabuada: "))

# for i in range(1, 11):
#     print(f"{int_num} x {i} = {int_num * i}")


#numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
numeros = list(range(1, 11))

# iterable (percorriveis)

for numero in numeros:
    print("{:-^18}".format(f"Tabuada do {numero}"))
    print()
    for i in numeros:
        resultado = numero * i
        print(f"  {numero} x {i} = {resultado}")
    print("-" * 18)