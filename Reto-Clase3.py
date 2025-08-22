pedido = input("Deme su nombre:")

pedidoSinEspacio = pedido.replace (" ","")
#nombre en mayuscula y minuscula
print(pedido.upper())
print(pedido.lower())

#La primera letra y la última letra
print(pedido[0])
print(pedido[-1])

#Cuantos caracteres tiene en total (sin contar espacios)
print(pedidoSinEspacio.__len__())
