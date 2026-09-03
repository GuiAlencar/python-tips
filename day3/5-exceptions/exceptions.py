#!/usr/bin/env python3

import os
import sys

# LBYL - Look Before you leap

# não garante a persistência do arquivo no momento da execução
# if os.path.exists("names.txt"):
#     print("O arquivo existe")
#     input("...") # Race Condition
#     names = open("names.txt").readlines()
# else:
#     print("[Error] File names.txt not found.")
#     sys.exit(1)

# if len(names) >= 3:
#     print(names[2])
# else:
#     print("[Error] Missing name in the list")
#     sys.exit(1)

# ------------------------------------------------------

# EAFP - Easy to ask forgiveness than permission
# (É mais fácil pedir perdão do que permissão)

try:
    names = open("names.txt").readlines()
except:
    print("[Error] File names.txt not found.")
    sys.exit(1)

try:
    print(names[2])
except:
    print("[Error] Missing name in the list")
    sys.exit(1)

