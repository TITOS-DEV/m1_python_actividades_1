print("===BIENVENIDOS A EL CINE LA ESTRELLA===")
pago = ""
while True:
    try:
        edad = int(input("Ingrese su edad: "))
        if edad <= 0:
            print("La edad ingresada no es valida, ingrese un numero positivo: ")
            continue
        elif edad > 1 and edad <= 5:
            print("Su entrada es totalmente gratuita")
            break
        elif edad > 5 and edad <= 11:
            print("Su entrada tiene un costo de $5.000")
            pago = input("Usted desea pagar la entrada? SI/NO: ").lower()
            if pago == "si":
                print("Gracias Bienvenido al Cine La Estrella!!!")
                break
        elif edad > 12 and edad <= 59:
            print("Su entrada tiene un costo de $8.000")
            pago  = input("Usted desea pagar la entrada? SI/NO: ").lower()
            if pago == "si":
                print("Gracias Bienvenido al Cine La Estrella!!!")
                break
        elif edad > 60:
            print("Usted obitne un descuento de adulto mayor!!")
            print("Su boleta tiene un costo de 4.000")
            pago = input("Usted desea pagar la entrada? SI/NO: ").lower()
            if pago == "si":
                print("Gracias Bienvenido al Cine La Estrella!!!")
                break
    except ValueError:
        print("La edad registrada no es valida, solo numeros")

