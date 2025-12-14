def ingresar_temperaturas():
    temperaturas = []
    for i in range(7):
        temp = float(input(f"Ingrese la temperatura del día {i + 1}: "))
        temperaturas.append(temp)
    return temperaturas


def calcular_promedio(temperaturas):
    return sum(temperaturas) / len(temperaturas)


# Programa principal
temperaturas = ingresar_temperaturas()
promedio = calcular_promedio(temperaturas)

print("Temperaturas ingresadas:", temperaturas)
print("Promedio semanal del clima:", promedio)