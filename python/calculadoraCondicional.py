print("=============================================")
print("            MI CALCULADORAR                  ")
print("=============================================")

while True:
    print("")
    print("¿Qué operación deseas realizar?")
    print("1. sumar")
    print("2. restar")
    print("3. salir")
    print("-------------------------------------------")

    opción = input("elige una opción: ")

    if opción == "1":
        num1 = input ("ingresa el primer número: ")
        num1 = int(num1)
        num2 = input ("ingresa el segundo número: ")
        num2 = int(num2)
        print("el resultado de la suma es:", num1 + num2)

    elif opción == "2":
        num1 = input ("ingresa el primer número: ")
        num1 = int(num1)
        num2 = input("ingresa el segundo número: ")
        num2 = int(num2)
        print("el resultado de la resta es:",num1-num2)
    elif opción == "3":
        print("¡gracias por usar la calculadora")
        break

    else:
        print("opción incorrecta. intenta nuevamente.")

    # Aqui podemos agregar más operaciones, como multiplicación y división.

print("=========================")
print("     ¡hasta pronto!      ")
print("=========================")

        
