print("Restaurante - Menú del día")

menu = 12000
bebida = 3000
iva = 0.08

print(f"Precio menú: ${menu}")
respuesta = input("¿Desea bebida? (s/n): ").strip().lower()

if respuesta == "s":
    sub = menu + bebida
else:
    sub = menu

iva_valor = sub * iva
total = sub + iva_valor

print(f"Subtotal: ${sub}")
print(f"IVA (8%): ${iva_valor}")
print(f"Valor con IVA: ${total}")
