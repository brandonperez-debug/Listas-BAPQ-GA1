import pyfiglet
from colorama import init, Fore, Back, Style

titulo = pyfiglet.figlet_format("Brandon")
print(Fore.WHITE + titulo + Style.RESET_ALL)

#Brandon

notas = []
for indice in range (1,6):
    while True:
        nota = int(input("Introduce la nota %d:" % indice))
        if nota >=0  and nota<=100: break
    notas.append(nota)

    #Muestro resultados

print("Notas: ", end ="")
for nota in notas:
    print(nota, " ", end="")
print()
print("Nota media: ", sum(notas)/len(notas))
print("Nota max: ", max(notas))
print("Nota min: ", min(notas))