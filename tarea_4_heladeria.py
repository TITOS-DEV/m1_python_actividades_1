print("===BIENVENIDO A LA HELADERIA FROSTY===")
print("Sabores:")
print("Chocolate: $4.000")
print("Vainilla: $3.500")
print("Si deseas agregar un topping cuesta $1.000 de adicion")
chocolate = 4000
vainilla= 3500
while True:
    sabor = input("Que sabor vas a querer: ").lower()
    if sabor == "chocolate":
        topping = input("Deseas agregar un topping?: SI/NO").lower()
    if topping == "si":
        print("El precio total es: ",chocolate+1000)
    else:
        print("El precio total es: ",chocolate)
        break
    elif sabor == "vainilla":
topping = input("Deseas agregar un topping?: SI/NO").lower()
if topping == "si":
        print("El precio total es: ",vainilla+1000)
else:
        print("El precio total es: ",vainilla)
        
    else:
print("El sabor no esta disponible...")