# Sistema básico de gestión de estudiantes

def registrar_estudiante():
    nombre = input("Ingrese el nombre del estudiante: ")

    while True:
        try:
            edad = int(input("Ingrese la edad: "))
            if edad > 0:
                break
            else:
                print("Edad inválida, intente otra vez")
        except:
            print("Debe ingresar un número")

    while True:
        try:
            nota1 = float(input("Ingrese nota 1: "))
            if 0 <= nota1 <= 5:
                break
            else:
                print("Nota inválida")
        except:
            print("Debe ingresar un número")

    while True:
        try:
            nota2 = float(input("Ingrese nota 2: "))
            if 0 <= nota2 <= 5:
                break
            else:
                print("Nota inválida")
        except:
            print("Debe ingresar un número")

    while True:
        try:
            nota3 = float(input("Ingrese nota 3: "))
            if 0 <= nota3 <= 5:
                break
            else:
                print("Nota inválida")
        except:
            print("Debe ingresar un número")

    return nombre, edad, nota1, nota2, nota3


def calcular_promedio(n1, n2, n3):
    return (n1 + n2 + n3) / 3


def evaluar_estado(promedio):
    if promedio >= 4.0:
        return "Aprobado"
    elif promedio >= 3.0:
        return "En recuperación"
    else:
        return "Reprobado"


def main():
    estudiantes = []

    while True:
        print("\n===== SISTEMA DE ESTUDIANTES =====")
        print("1. Registrar estudiante")
        print("2. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            nombre, edad, n1, n2, n3 = registrar_estudiante()

            promedio = calcular_promedio(n1, n2, n3)
            estado = evaluar_estado(promedio)

            print("\n===== RESULTADO =====")
            print("Nombre:", nombre)
            print("Edad:", edad)
            print("Nota 1:", n1)
            print("Nota 2:", n2)
            print("Nota 3:", n3)
            print("Promedio:", round(promedio, 2))
            print("Estado:", estado)

            estudiantes.append(promedio)

        elif opcion == "2":
            print("\n===== RESUMEN FINAL =====")

            total = len(estudiantes)
            print("Total de estudiantes registrados:", total)

            if total > 0:
                promedio_general = sum(estudiantes) / total
                print("Promedio general del grupo:", round(promedio_general, 2))
            else:
                print("Promedio general del grupo: 0")

            print("Programa finalizado.")
            break

        else:
            print("Opción inválida, intente nuevamente")


main()