import pyfiglet
from colorama import init, Fore, Back, Style

titulo = pyfiglet.figlet_format("Brandon")
print(Fore.WHITE + titulo + Style.RESET_ALL)

#Brandon

lista1= []
lista2= []
#Recorro la lista1  y leo cada elemento por teclado.
for indice in range (1,6):
    lista1.append(input("Dame la cadena %d: " % indice))

    # copio la lista 1 en la lista2 en orden inverso
    lista2 = lista1[::-1]

    #recorro el vector2 para mostrarlo
    for cadena in lista2:
        print(cadena)