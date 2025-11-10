print("==BIENVENIDO A LA LIBRERIA EL SABER==")
libro = 25000.0  
desc = 0.15 
cupon = 0.10      
validar_cupon = "LIBRO01"
total = libro
print(f"El precio base del libro es: ${libro}")
respuesta_estudiante = input("¿Eres estudiante? (s/n): ").strip().lower()
if respuesta_estudiante != 's':
    print("No eres estudiante. No se aplica ningún descuento.")
else:
    precio_estudiante = libro * (1 - desc)
    total = precio_estudiante
    print("Se aplicó el 15% de descuento de estudiante.")
    respuesta_cupon = input("Ingresa tu cupón (o presiona Enter si no tienes): ").strip().upper()
    if respuesta_cupon == validar_cupon:
        precio_con_cupon_adicional = total * (1 - cupon)
        total = precio_con_cupon_adicional
        print(f"Cupón {validar_cupon} válido. Se aplicó un 10% adicional.")
        
    elif respuesta_cupon != "":
        print("Cupón no válido. Solo se mantiene el descuento de estudiante.")
        
    else:
        print("No se aplicó cupón adicional.")

print("--- RESUMEN DE LA COMPRA ---")
print(f"Precio Original: {libro}")

print(f"Precio Final a Pagar: {total}")
