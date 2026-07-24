#!/usr/bin/env python3

"""
Os resultados serão salvos em `infixcalc.log`
"""

import os
import sys

from datetime import datetime

# pega argumentos depois do nome do script
arguments = sys.argv[1:]

#TODO: Exceptions
if not arguments:
    operation = input("operação: ")
    # n1 = float(input("n1: "))
    # n2 = float(input("n2: "))
    n1 = input("n1: ")
    n2 = input("n2: ")
    arguments = [operation, n1, n2]
elif len(arguments) != 3:
    print("Número de argumentos inválido")
    print("ex: `sum 5 5`")
    sys.exit(1)

operation, *nums = arguments

valid_operations = ["sum", "sub", "mul", "div"]
if operation not in valid_operations:
    print("Operação Inválida")
    print(valid_operations)
    sys.exit(1)

validated_nums = []
for num in nums:
    # TODO: Repetição while + exceptions
    if not num.replace(".", "").isdigit():
        print(f"Número inválido {num}")
        sys.exit(1)
    if "." in num:
        num = float(num)
    else:
        num = int(num)
    validated_nums.append(num)

n1, n2 = validated_nums

# TODO: Usar dict de funcoes
# if operation == "sum":
#     result = n1 + n2
# elif operation == "sub":
#     result = n1 - n2
# elif operation == "mul":
#     result = n1 * n2
# elif operation == "div":
#     result = n1 / n2

operations = {
    "sum": lambda n1,n2: n1 + n2,
    "sub": lambda n1,n2: n1 - n2,
    "mul": lambda n1,n2: n1 * n2,
    "div": lambda n1,n2: n1 / n2,
}

result = operations[operation](n1,n2)

path = os.curdir
filepath = os.path.join(path, "infixcalc.log")
timestamp = datetime.now().isoformat()
user = os.getenv('USER', 'anonymous')

with open(filepath, "a") as file_:
    file_.write(f"{timestamp} - {user} - {operation}, {n1}{n2} = {result}\n")

print(f"O resultado é {result}")