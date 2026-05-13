print("PROGRAMA DE CALIFICACIONES S&S:)")
print("===|===========|===========|===")

continuar = "si"

while continuar == "si":

    nombre = input("\nIngrese el nombre del estudiante: ")

    suma = 0

    for contador in range(1, 6):

        nota_valida = "no"

        while nota_valida == "no":

            if contador == 1:
                nota = input("Ingrese la primera nota: ")

            elif contador == 2:
                nota = input("Ingrese la segunda nota: ")

            elif contador == 3:
                nota = input("Ingrese la tercera nota: ")

            elif contador == 4:
                nota = input("Ingrese la cuarta nota: ")

            else:
                nota = input("Ingrese la quinta nota: ")

            try:
                nota = float(nota)

                if nota >= 0 and nota <= 5:

                    suma = suma + nota
                    nota_valida = "si"

                else:
                    print("Error: la nota debe estar entre 0 y 5")

            except:
                print("Error: solo se permiten números")

    promedio = suma / 5

    print("\nRESULTADOS DEL ESTUDIANTE")
    print("Estudiante:", nombre)
    print("Promedio:", promedio)

    if promedio >= 4.5:
        print("Estado: Excelente")

    elif promedio >= 3.5:
        print("Estado: Aprobado")

    else:
        print("Estado: Reprobado")

    continuar = input("\n¿Desea evaluar otro estudiante? (si/no): ")

print("Programa finalizado:)")

