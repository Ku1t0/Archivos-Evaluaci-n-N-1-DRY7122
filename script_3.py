print("Bienvenidos al programa de ACL V4")
while True:
    acl = 0
    try:
        acl = int(input("Ingrese el numero de ACL: \n"))
        if acl <= 100:
            print("La ACL es estandar")
        elif acl > 100:
            print("La ACL es extendida")
    except ValueError:
        print("Entrada inválida. Por favor, ingrese un número entero.") # This message should be part of the except block

    continuar = input("¿Desea ingresar otro número de ACL? (sí/no): ").lower()
    if continuar not in ['si', 'sí']:
        break
print("fin programa")
