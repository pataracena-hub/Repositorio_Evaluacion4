#Sistema de Gestion de Estudiantes

coleccion_estudiantes = []

def menu():
    print("=====MENU PRINCIPAL=====")
    print("1.Agregar Estudiante")
    print("2.Buscar Estudiante")
    print("3.Eliminar Estudiante")
    print("4.Actualizar Estado")
    print("5.Mostrar Estudiantes")
    print("6.Salir")

def validar_nombre(texto:str):
    return texto.strip() != ""

def validar_edad(edad:int):
    return edad > 0

def validar_nota(nota:float):
    return nota >= 1.0 and nota <= 7.0

def leer_opcion():
    while True:
        try:
            opcion = int(input("ingrese una opcion (1/6): "))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("la opcion ingresada no es valida")
        except ValueError:
            print("Caracter no valido")

def agregar_estudiante(nombre:str, edad:int, nota:float, aprobado:bool):
    coleccion = {
        "nombre": nombre,
        "edad": edad,
        "nota": nota,
        "aprobado": aprobado
    }
    
    coleccion_estudiantes.append(coleccion)

    print("Estudiante agregado con exito!!!")

def validacion_estudiantes():
    nombre = input("Ingrese el nombre del estudiante que agregara: ")
    if not validar_nombre():
        print("El nombre no puede estar vacio ni ser espacion es blanco")
        return
   
    try:
        edad = int(input("Ingrese la edad del estudiante: "))
        if not validar_edad():
            print("La edad debe ser un numero entero mayor que 0")
            return
    except ValueError:
        print("Valor invalido")

    try:
        nota = float(input("ingrese la nota del estudiante: "))
        if not validar_nota():
            print("La nota debe ser un numero decimal entre 1.0 y 7.0")
            return
    except ValueError:
        print("Valor invalido")

    aprobado = nota >= 4.0

    agregar_estudiante(nombre, edad, nota, aprobado)

def buscar_estudiante(nombre:str):
    for p in coleccion_estudiantes:
        if p["nombre"].lower() == nombre.lower():
            print(f"\nNombre: {p['nombre']}\nEdad: {p['edad']}\nNota: {p['nota']}\nEstado: {p['aprobado']}")
            return p
    print("No se encontro niun registro del estudiante")
    return None

def eliminar_estudiante(nombre:str):
    for p in coleccion_estudiantes:
        if p["nombre"].lower() == nombre.lower():
            coleccion_estudiantes.remove(p)
            print("Estudiante eliminado correctamente!!")
            return
    print("el estudiante ingresado no se encuentra registrado")

def actualizar_lista_estudiante(nombre:str):
    coleccion = None
    
    for p in coleccion_estudiantes:
        if p["nombre"].lower() == nombre.lower():
            coleccion = p
            break
    if not coleccion:
        print("no se encontro el estudiante solicitado")
        return
    
    if coleccion["aprobado"] >= 4.0:
        coleccion["aprobado"] = True
    else:
        coleccion["aprobado"] = False
    
    print("Acualizacion de Estado Correcta!!")

def mostrar_estudiantes():
    if not coleccion_estudiantes:
        print("No hay estudiantes registrados")
        return
    
    print("\n---- LISTA DE ALUMNOS REGISTRADOS ----")
    
    for i, p in enumerate(coleccion_estudiantes, 1):
        estado_aprobado = True if p["aprobado"] else False
        print(f"{i}. NOMBRE: {p['nombre']} | EDAD: {p['edad']} | NOTA: {p['nota']} | APROBADO: {estado_aprobado}")

def iniciar_sistema():
    while True:
        menu()
        opcion = leer_opcion()

        if opcion == 1:
            validacion_estudiantes()
        elif opcion == 2:
            nombre = input("ingrese el nombre del estudiante a buscar: ")
            buscar_estudiante(nombre)
        elif opcion == 3:
            nombre = input("ingrese el estudiante a eliminar: ")
            eliminar_estudiante(nombre)
        elif opcion == 4:
            nombre = input("ingrese el el nombre del estudiante para actualizar")
            actualizar_lista_estudiante(nombre)
        elif opcion == 5:
            mostrar_estudiantes()
        elif opcion == 6:
            print("Gracias por usar el sistema. Vuelva Pronto")
            break

iniciar_sistema()




    

    



    



