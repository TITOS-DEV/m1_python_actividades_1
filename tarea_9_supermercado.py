print("Supermercado - AHORROMAX")
precio = 2000
while True:
    try:
        unidades = int(input("Ingrese la cantidad de unidades: ").strip())
        if unidades < 0:
            print("Error: la cantidad no puede ser negativa.")
            continue
        break
    except ValueError:
        print("Error: ingrese un número entero válido.")

subtotal = unidades * precio
if unidades >= 30:
    desc_cantidad = 0.15
elif unidades > 10:
    desc_cantidad = 0.05
else:
    desc_cantidad = 0.0

descuento = subtotal * desc_cantidad
total_desc = subtotal - descuento
envio = 5000 if total_desc < 50000 and unidades > 0 else 0
total_final = total_desc + envio
print(f"Subtotal: {subtotal}")
print(f"Descuento ({int(desc_cantidad*100)}%): -{descuento}")
print(f"Envío: {(envio) if envio else 'Gratis'}")
print(f"Total a pagar: {total_final}")