print("Empresa===TecnoPlus===")
while True:
    try:
        tecnica = float(input("Ingrese la nota de la prueba técnica (0.0 - 5.0): ").strip())
        if 0.0 <= tecnica <= 5.0:
            break
        else:
            print("Error: la nota debe estar entre 0.0 y 5.0.")
    except ValueError:
        print("Error: ingrese un número válido.")
while True:
    try:
        logica = float(input("Ingrese la nota de la prueba lógica (0.0 - 5.0): ").strip())
        if 0.0 <= logica <= 5.0:
            break
        else:
            print("Error: la nota debe estar entre 0.0 y 5.0.")
    except ValueError:
        print("Error: ingrese un número válido.")
nota_final = tecnica * 0.7 + logica * 0.3
print(f"Nota final: {nota_final:.2f}")
if nota_final >= 3.0:
    print("Resultado: Aprueba")
elif nota_final >= 2.0:
    print("Resultado: Pasa a revisión")
else:
    print("Resultado: Reprobó")