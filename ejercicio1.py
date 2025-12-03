# 1. Guardar la contraseña correcta en una variable
contraseña_consola= "admin123"


# 2. Pedir al usuario que ingrese la contraseña
contraseña_ingresada = input("Por favor, ingrese la contraseña: ")

# 3. Verificar 
if contraseña_ingresada == contraseña_consola:
    print("Bienvenido")
else:
    print("Contraseña incorrecta.")