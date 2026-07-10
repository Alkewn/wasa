def UPTDA(busqueda, lista):
    lista={}
    busqueda=input("que desea buscar: ")
    for webadas in lista:
        if webadas==busqueda:
            print(lista)
def leer_opcion():
    while True:
        opcion=input("Que opcion desea ingresar: ")
        try:
            opcion_numero=int(opcion)
            return opcion_numero
        except ValueError:
            print("Opcion invalida")

def agregar_arreglo(lista:dict, lista2:dict):
    """sexito rico"""
    while True:
        codigo = input("ingrese su codigo: ").strip().upper()
        if len(codigo)==0:
            print("error, codigo invalido")
        elif codigo in lista:
            print("error, codigo ya ha sido ingresado previamente, intentelo denuevo con un codigo no usado")
        else:
            break

    while True:
        nombre = input("Que nombre de planta: ").strip().lower().capitalize()
        if len(nombre)==0:
            print("error, nombre invalido")
        else:
            break

    while True:
        tipo = input("Que tipo: ").strip().lower().capitalize()
        if len(tipo)==0:
            print("error, tipo invalido")
        else:
            break

    while True:
        color = input("Que color: ").strip().lower().capitalize()
        if len(color)==0:
            print("error, color invalido")
        else:
            break
    
    while True:
        tamaño = input("Que tamaño: ").strip()
        if len(tamaño)==0 or tamaño not in ("S","M","L"):
            print("error, tamaño invalido")
        else:
            break
    
    while True:
        tarjeta = input("tarjeta?: ").strip().lower()
        if len(tarjeta)==0 or tarjeta not in ("s", "n"):
            print("error, tarjeta es invalido")
        else:
            tarjeta_bool=bool
            if tarjeta=="s":
                tarjeta_bool=True
                break
            elif tarjeta=="n":
                tarjeta_bool=False
                break

    while True:
        try:
            precio=int(input("ingresse plata: "))
            if precio > 0:
                break
            else:
                print("error")
        except ValueError:
            print("error")


    while True:
        try:
            unidades=int(input("ingresse unidades: "))
            if unidades > 0:
                break
            else:
                print("error")
        except ValueError:
            print("error")

    lista[codigo] = [nombre, tipo, tamaño, tarjeta_bool, color]
    lista2[codigo] = [precio, unidades]
    print(lista, "\n" , lista2)
    return lista, lista2

variable=""           
arreglos={}
bodega={}
while True:
    print("menu 1 2 3 4 5 6")
    opcion=leer_opcion()
    match opcion:
        case 1:
            UPTDA(variable, arreglos)
        case 2:
            pass
        case 3:
            pass
        case 4:
            arreglos=agregar_arreglo(arreglos, bodega)
        case 5:
            pass
        case 6:
            print("chao")
            break