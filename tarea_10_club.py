print("====BIENVENIDO AL CLUB NOCHE ESTELAR====")
edad=int(input("Ingrese su edad: ").strip())
if edad<18:
    print("Acceso denegado. Debe ser mayor de edad para ingresar al club.")
else:
    print("Edad verificada.")
    documento=input("Tiene su documento de identidad s/n: ").strip()
    if documento=="n":
        print("Si no tiene documento no puede ingresar.")
    else:
        print("Bienvenido al club. Disfrute su noche!")