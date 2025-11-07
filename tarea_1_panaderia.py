print("==Bienvenido a Panaderia de don Pacho==")
pan= int(300)
cantidad = int(input("Ingrese la cantidad de panes que desea adquirir: "))
sub = pan*cantidad
desc1 = sub*0.10
desc2= sub*0.20
if cantidad > 20 and cantidad <=49:
    print("Subtotal: ",sub)
    print("El descuento es de 10% ")
    print("El total es: ",sub-desc1)
elif cantidad >= 50:
    print("Subtotal: ",sub)
    print("El descuento es de 20% ")
    print("El total es: ",sub-desc2)
else:
    print("Subtotal: ",sub)
    print("No obtienes descuento")
    print("Total:",sub)