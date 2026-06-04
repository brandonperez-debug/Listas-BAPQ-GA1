import pyfiglet
from colorama import init, Fore, Back, Style

titulo = pyfiglet.figlet_format("Brandon")
print(Fore.WHITE + titulo + Style.RESET_ALL)

#Brandon

#SE CREAN LAS LISTAS VACIAS
lista1 = []
lista2 = []
lista3 = []
#FOR PARA RECORRER Y AGREGAR DATOS
for indice in range(1,6):
    lista1.append(int(input("Introduce el elemento %d del vector1:" % indice)))
#FOR PARA RECORRER Y AGREGAR DATOS
for indice in range(1,6):
    lista2.append(int(input("Introduce el elemento %d del vector2:" % indice)))
for indice in range(0,5):
    lista3.append(lista1[indice] + lista2[indice])

#SE MUESTRA UN MENSAJE
print("La suma de los vectores es:")
#SE RECORRE LA LISTA 3
for numero in lista3:
    print(numero," ",end="")