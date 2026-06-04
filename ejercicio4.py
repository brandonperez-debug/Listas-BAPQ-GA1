import pyfiglet
from colorama import init, Fore, Back, Style

titulo = pyfiglet.figlet_format("Brandon")
print(Fore.WHITE + titulo + Style.RESET_ALL)

#BAPQ

#SE CREA UNA LISTA VACIA
lista = []
#SE PIDEN DATOS
numero = int(input("Introduce un número en la lista:"))
while numero>=0:
    lista.append(numero)
    numero = int(input("Introduce un número en la lista:"))

#SE RECORRE LA LISTA
for numero in lista:
    print(numero," ",end="")