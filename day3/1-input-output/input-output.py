# nome = input("Qual seu nome? ").strip()

# print(f"Olá, {nome}!")

## PEGANDO VARIAVEIS DE AMBIENTE DO SISTEMA OPERACIONAL
# import os
# print(os.environ)

# if "LANG" in os.environ:
#     print(os.environ["LANG"])

# print(os.getenv("NUMBER", "1"))

# #############################################################

import os
import sys

print(f"{sys.argv=}")
arguments = {
    "lang": None,
    "count": 1,
}

for arg in sys.argv[1:]:
    # TODO: tratar erros de argumentos mal formatados
    key, value = arg.split("=")
    key = key.lstrip("-").strip()
    value = value.strip()
    if key not in arguments:
        print(f"Argumento desconhecido: {key}")
        sys.exit()
    arguments[key] = value

current_language =  arguments["lang"]
if current_language is None:
    current_language = os.getenv("LANG", "en_US")[:5]

msg = "Hello, World!"


# Aqui aplicamos a condicional

if current_language == "pt_BR":
	msg = "Olá, Mundo!"
elif current_language == "it_IT":
	msg = "Ciao, Mondo!"
elif current_language == "fr_FR":
	msg = "Bonjour, Monde!"

print(msg[current_language] * int(arguments["count"]))
    