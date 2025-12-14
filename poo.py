class ClimaSemanal:
    def __init__(self):
        self.temperaturas = []

    def ingresar_temperatura(self):
        for i in range(7):
            temp = float(input(f"Ingrese la temperatura del día {i + 1}: "))
            self.temperaturas.append(temp)

    def calcular_promedio(self):
        return sum(self.temperaturas) / len(self.temperaturas)

    def mostrar_resultados(self):
        print("Temperaturas ingresadas:", self.temperaturas)
        print("Promedio semanal del clima:", self.calcular_promedio())


clima = ClimaSemanal()
clima.ingresar_temperatura()
clima.mostrar_resultados()