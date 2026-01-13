usuarios_prohibidos = ["admin","root"]
entrada_usuario = input("Ingresa tu nombre: ").strip().lower()

if entrada_usuario in usuarios_prohibidos:
    print("Este usuario no es permitido")

elif len(entrada_usuario) < 3:
    print ("Nombre muy corto")
    
elif len(entrada_usuario) > 15:
    print ("nombre muy largo")
    
else:
    print (f"Usuario {entrada_usuario.title()} creado con exito")