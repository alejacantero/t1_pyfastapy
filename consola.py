
from src.templates.controlles import (
    create_trainee,
    get_all_trainees,
    get_trainee_by_id,
    get_trainee_by_document,
    update_trainee,
    delete_trainee
)

from src.models.model import TraineeModel, TraineeUpdateModel
from pydantic import ValidationError


# Mostrar los datos de un aprendiz
def mostrar_aprendiz(trainee):

    print("\n========== DATOS DEL APRENDIZ ==========")
    print(f"ID: {trainee['id']}")
    print(f"Documento: {trainee['document']}")
    print(f"Nombre: {trainee['name']}")
    print(f"Apellido: {trainee['last_name']}")
    print(f"Correo: {trainee['email']}")
    print(f"Edad: {trainee['age']}")
    print(f"Programa: {trainee['program']}")
    print(f"Ficha: {trainee['record_number']}")
    print("========================================")


# Registrar un aprendiz
def registrar_aprendiz():

    print("\n========== REGISTRAR APRENDIZ ==========")

    try:
        document = input("Documento: ")

        if get_trainee_by_document(document):
            print("\nYa existe un aprendiz con ese documento.")
        else:
            name = input("Nombre: ")
            last_name = input("Apellido: ")
            email = input("Correo: ")
            age = input("Edad: ")
            program = input("Programa: ")
            record_number = int(input("Número de ficha: "))

            trainee = TraineeModel(
                document=document,
                name=name,
                last_name=last_name,
                email=email,
                age=age,
                program=program,
                record_number=record_number
            )

            resultado = create_trainee(trainee)

            print("\nAprendiz registrado correctamente.")
            mostrar_aprendiz(resultado)

    except ValueError:
        print("\nEl número de ficha debe ser un número entero.")

    except ValidationError as error:
        print("\nLos datos ingresados no son válidos:")
        print(error)

    except Exception as error:
        print(f"\nError al registrar el aprendiz: {error}")


# Mostrar todos los aprendices
def listar_aprendices():

    print("\n========== LISTA DE APRENDICES ==========")

    try:
        aprendices = get_all_trainees()

        if len(aprendices) == 0:
            print("\nNo hay aprendices registrados.")
        else:
            for aprendiz in aprendices:
                mostrar_aprendiz(aprendiz)

    except Exception as error:
        print(f"\nError al consultar aprendices: {error}")


# Buscar por documento
def buscar_por_documento():

    print("\n========== BUSCAR POR DOCUMENTO ==========")

    document = input("Ingrese el documento: ")

    try:
        trainee = get_trainee_by_document(document)

        if trainee:
            mostrar_aprendiz(trainee)
        else:
            print("\nNo se encontró ningún aprendiz.")

    except Exception as error:
        print(f"\nError en la búsqueda: {error}")


# Buscar por ID
def buscar_por_id():

    print("\n========== BUSCAR POR ID ==========")

    id = input("Ingrese el ID del aprendiz: ")

    try:
        trainee = get_trainee_by_id(id)

        if trainee:
            mostrar_aprendiz(trainee)
        else:
            print("\nNo se encontró ningún aprendiz.")

    except Exception as error:
        print(f"\nError en la búsqueda: {error}")


# Editar aprendiz
def editar_aprendiz():

    print("\n========== EDITAR APRENDIZ ==========")

    id = input("Ingrese el ID del aprendiz: ")

    try:
        trainee = get_trainee_by_id(id)

        if not trainee:
            print("\nNo se encontró ningún aprendiz.")
        else:
            mostrar_aprendiz(trainee)

            print("\nDeje vacío el campo si desea conservar su valor.")

            datos = {}

            name = input("Nuevo nombre: ")
            if name:
                datos["name"] = name

            last_name = input("Nuevo apellido: ")
            if last_name:
                datos["last_name"] = last_name

            email = input("Nuevo correo: ")
            if email:
                datos["email"] = email

            age = input("Nueva edad: ")
            if age:
                datos["age"] = age

            program = input("Nuevo programa: ")
            if program:
                datos["program"] = program

            record_number = input("Nuevo número de ficha: ")
            if record_number:
                datos["record_number"] = int(record_number)

            if datos:
                trainee_update = TraineeUpdateModel(**datos)

                resultado = update_trainee(id, trainee_update)

                if resultado:
                    print("\nAprendiz actualizado correctamente.")
                    mostrar_aprendiz(resultado)
                else:
                    print("\nNo fue posible actualizar el aprendiz.")
            else:
                print("\nNo se realizaron cambios.")

    except ValueError:
        print("\nEl número de ficha debe ser un entero.")

    except ValidationError as error:
        print("\nLos datos ingresados no son válidos:")
        print(error)

    except Exception as error:
        print(f"\nError al actualizar: {error}")


# Eliminar aprendiz
def eliminar_aprendiz():

    print("\n========== ELIMINAR APRENDIZ ==========")

    id = input("Ingrese el ID del aprendiz: ")

    try:
        trainee = get_trainee_by_id(id)

        if trainee:
            mostrar_aprendiz(trainee)

            confirmacion = input(
                "\n¿Está seguro de eliminar este aprendiz? (S/N): "
            )

            if confirmacion.upper() == "S":
                resultado = delete_trainee(id)

                if resultado:
                    print("\nAprendiz eliminado correctamente.")
                else:
                    print("\nNo fue posible eliminar el aprendiz.")
            else:
                print("\nOperación cancelada.")

        else:
            print("\nNo se encontró ningún aprendiz.")

    except Exception as error:
        print(f"\nError al eliminar: {error}")


# Menú principal
def menu():

    opcion = ""

    while opcion != "7":

        print("\n")
        print("========================================")
        print("       SISTEMA DE APRENDICES SENA")
        print("========================================")
        print("1. Registrar aprendiz")
        print("2. Listar todos los aprendices")
        print("3. Buscar aprendiz por documento")
        print("4. Buscar aprendiz por ID")
        print("5. Editar aprendiz")
        print("6. Eliminar aprendiz")
        print("7. Salir")
        print("========================================")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            registrar_aprendiz()

        elif opcion == "2":
            listar_aprendices()

        elif opcion == "3":
            buscar_por_documento()

        elif opcion == "4":
            buscar_por_id()

        elif opcion == "5":
            editar_aprendiz()

        elif opcion == "6":
            eliminar_aprendiz()

        elif opcion == "7":
            print("\nSaliendo del sistema...")

        else:
            print("\nOpción incorrecta. Intente nuevamente.")


# Ejecutar programa
if __name__ == "__main__":
    menu()
