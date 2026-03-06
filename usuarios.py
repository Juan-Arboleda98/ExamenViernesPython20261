from datos import usuarios

def registroUsuario():
    correo = input("Ingrese correo: ")
    password = input("Ingrese contraseña: ")

    usuario = {
        "correo": correo,
        "password": password
    }

    usuarios.append(usuario)
    print("Usuario registrado correctamente")


def inicioSesion():

    intentos = 4

    while intentos > 0:

        correo = input("Correo: ")
        password = input("Contraseña: ")

        for usuario in usuarios:
            if usuario["correo"] == correo and usuario["password"] == password:
                print("Login exitoso")
                return True

        intentos -= 1
        print("Credenciales incorrectas. Intentos restantes:", intentos)

    print("Cuenta bloqueada temporalmente")
    return False