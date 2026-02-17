def cifrar():
    print("\n--- CIFRAR ---")
    print("1) Español")
    print("2) Ingles")
    opcion = input("\nSeleccione abecedario: ")
    des = int(input("Agregue desplazamiento: "))
    texto = input("Ingrese el texto a cifrar: ")  

    alfabetoing = ["a","b","c","d","e","f","g","h","i","j","k","l","m",
                   "n","o","p","q","r","s","t","u","v","w","x","y","z"]

    alfabetoes = ["a","b","c","d","e","f","g","h","i","j","k","l","m",
                  "n","ñ","o","p","q","r","s","t","u","v","w","x","y","z"]
                  
    if opcion == "1":
        alfabeto = alfabetoes
    else:
        alfabeto = alfabetoing
        
    resultado = ""
    
    for letra in texto:
        es_mayuscula = letra.isupper()
        letra_min = letra.lower()
        
        if letra_min in alfabeto:
            indice = alfabeto.index(letra_min)
            nuevo_indice = (indice + des) % len(alfabeto)
            letra_cifrada = alfabeto[nuevo_indice]
            
            if es_mayuscula:
                resultado += letra_cifrada.upper()
            else:
                resultado += letra_cifrada
        else:
            resultado += letra  

    print("Texto cifrado:", resultado)

        

def descifrar():
    print("\n--- DESCIFRAR ---")
    print("1) Español")
    print("2) Ingles")
    opcion2 = input("\nSeleccione abecedario: ")
    des = int(input("Agregue desplazamiento: "))
    texto = input("Ingrese el texto a descifrar: ") 
    
    alfabetoing = ["a","b","c","d","e","f","g","h","i","j","k","l","m",
                   "n","o","p","q","r","s","t","u","v","w","x","y","z"]

    alfabetoes = ["a","b","c","d","e","f","g","h","i","j","k","l","m",
                  "n","ñ","o","p","q","r","s","t","u","v","w","x","y","z"]
                  
    if opcion2 == "1":
        alfabeto = alfabetoes
    else:
        alfabeto = alfabetoing
        
    resultado = ""
    
    for letra in texto:
        es_mayuscula = letra.isupper()
        letra_min = letra.lower()
        
        if letra_min in alfabeto:
            indice = alfabeto.index(letra_min)
            nuevo_indice = (indice - des) % len(alfabeto)
            letra_descifrada = alfabeto[nuevo_indice]
            
            if es_mayuscula:
                resultado += letra_descifrada.upper()
            else:
                resultado += letra_descifrada
        else:
            resultado += letra
    
    print("Texto descifrado:", resultado)

def salir():
    print("\nSaliendo del programa...")


def mostrar_menu():
    print("\n===== MENÚ PRINCIPAL =====")
    print("1) Cifrar")
    print("2) Descifrar")
    print("3) Salir")


def menu_principal():
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            cifrar()
        elif opcion == "2":
            descifrar()
        elif opcion == "3":
            salir()
            break
        else:
            print("Opción inválida. Intente nuevamente.")



menu_principal()