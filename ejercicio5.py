import pyfiglet
from colorama import init, Fore, Back, Style

titulo = pyfiglet.figlet_format("Brandon")
print(Fore.WHITE + titulo + Style.RESET_ALL)

#Brandon

#SE IMPORTA EL RANDOM
import random
lista = []
#SE RECORRE
for indice in range(1,11):
    lista.append(random.randint(1,10))
# ORDENO LA LISTA
lista.sort()

# RECORRO EL VECTOR ORDENADO
for numero in lista:
    print(numero," ",end="")