pacientes=[
    {"nombre": "Aquiles Baeza", "prevision": "Fonasa",
     "temperatura":34.6, "grave": False}
]

def validarEstado(temp):
    if temp>39:
        return True
    else:
        return False

while True:
    try:
        print("1.- Ingresar paciente")
        print("2.- Quitar paciente")
        print("3.- Tomar temperatura")
        print("4.- Cobra atención")
        print("5.- Salir")
        op=int(input("Seleccione: "))
        match op:
            case 1:
                nombre=input("Ingrese el nombre: ")
                prevision=input("Ingrese previsión: ")
                temp=float(input("Ingrese la temperatura: "))
                pacientes.append({"nombre": nombre, "prevision": prevision, "temperatura": temp,
                                  "grave": validarEstado(temp)})
                print(pacientes[1["grave"]])
            case 5:
                break
    except:
        print("xfff")