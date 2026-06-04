import pyfiglet
from colorama import init, Fore, Back, Style

titulo = pyfiglet.figlet_format("Brandon")
print(Fore.WHITE + titulo + Style.RESET_ALL)

#Brandon

#LISTA CON DIAS
dias = [31,28,31,30,31,30,31,31,30,31,30,31]
#LISTA CON LOS MESES
nombre_mes = ["Enero","Febrero","Marzo","Abril","Mayo","Junio",
              "Julio","Agosto","Septiembre","Octubre","Noviembre","Diciembre"]
#WHILE PARA RECORRER
while True:
    mes = int(input("Introduce un mes (1-12):"))
    #SE COMPARA CON IF
    if mes < 1 or mes > 12:
        print("Error: mes incorrecto.")
    if mes>=1 and mes<=12: break
print("El mes de",nombre_mes[mes-1],"tiene",dias[mes-1],"días.")