SELECCIONES = {
    1015: "Fútbol",
    1030: "Basketball",
    1045: "Ciclismo"
}
def llenar_matriz(num_estudiantes=100):
    matriz = []
    print("\n🏃🏻‍➡️🏃🏻‍➡️🏃🏻‍➡️Ingreso de Estudiantes Deportistas🏃🏻‍♂️🏃🏻‍♂️🏃🏻‍♂️")
    for i in range(num_estudiantes):
        print(f"\nEstudiante {i + 1}")
        while True:
            try:
                cedula = int(input("Cédula: "))
                break
            except ValueError:
                print("Cédula inválida")
        while True:
            try:
                sexo = int(input("Sexo, mujer 🧍🏻‍♀️ ingresa 1, hombre 🧍🏻‍♂️ ingresa 2:"))
                if sexo in [1, 2]:
                    break
                else:
                    print("Ingrese 1 para Mujer o 2 para Hombre.")
            except ValueError:
                print("Entrada inválida, ingrese solo números.")
        while True:
            try:
                edad = int(input("Edad: "))
                if edad > 0:
                    break
                else:
                    print("La edad debe ser positiva.")
            except ValueError:
                print("Edad inválida, debe ser un número.")
        while True:
            try:
                cod_seleccion = int(input("Código de selección (1015, 1030, 1045): "))
                if cod_seleccion in SELECCIONES:
                    break
                else:
                    print("Código no válido. Intente con 1015, 1030 o 1045.")
            except ValueError:
                print("Entrada inválida, ingrese solo números.")
        estudiante = [cedula, sexo, edad, cod_seleccion]
        matriz.append(estudiante)
    return matriz
def mostrar_matriz(matriz):
    print("\n🏃🏻‍➡️🏃🏻‍➡️🏃🏻‍➡️ Lista de Estudiantes Deportistas 🏃🏻‍♂️🏃🏻‍♂️🏃🏻‍♂️")
    print("Cédula\tSexo\tEdad\tSelección")
    for est in matriz:
        sexo_str = "Mujer" if est[1] == 1 else "Hombre"
        deporte = SELECCIONES.get(est[3], "Desconocido")
        print(f"{est[0]}\t{sexo_str}\t{est[2]}\t{deporte}")
def porcentaje_genero(matriz):
    total = len(matriz)
    mujeres = sum(1 for est in matriz if est[1] == 1)
    hombres = total - mujeres
    porc_mujeres = (mujeres / total) * 100
    porc_hombres = (hombres / total) * 100
    print(f"\nPorcentaje de Mujeres: {porc_mujeres:.2f}%")
    print(f"Porcentaje de Hombres: {porc_hombres:.2f}%")
def deportistas_por_seleccion(matriz):
    conteo = {cod: 0 for cod in SELECCIONES}
    for est in matriz:
        if est[3] in conteo:
            conteo[est[3]] += 1
    print("\n🏃🏻‍➡️🏃🏻‍➡️🏃🏻‍➡️ Deportistas por Selección 🏃🏻‍♂️🏃🏻‍♂️🏃🏻‍♂️")
    for cod, nombre in SELECCIONES.items():
        print(f"{nombre}: {conteo[cod]} deportistas")
def main():
    estudiantes = llenar_matriz()
    mostrar_matriz(estudiantes)
    porcentaje_genero(estudiantes)
    deportistas_por_seleccion(estudiantes)
main()