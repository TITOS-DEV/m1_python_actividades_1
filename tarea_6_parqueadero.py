print("====BIENVENIDO A RAPIDCAR====")
hora = 2000
cantidad = int(input("Cuantas horas has estado en RapidCar?: "))
while True:
    if cantidad < 0:
        cantidad = int(input("El numero es invalido, digitar de nuevo: "))
        continue
    if cantidad == 0:
        print("El costo de su estadia es de: 5.000")
        break
    total = hora*cantidad
    print("El costo de su estadia es de: ",total+5000)
    break
