from base.cliente import Cliente
from base.clientefrecuente import ClienteFrecuente
from base.producto import Producto
from base.pedido import Pedido
from base.cafeteria import Cafeteria

cafeteria = Cafeteria()
print(f"\n Cafeteria las delicias de Octavia")
print(f"Realizado por: Ami Camila Nava Gutiérrez")
#clientes
cliente1 = Cliente("Jackie Taylor")
cliente2 = ClienteFrecuente("Shauna Shipman", 0.20)

cafeteria.agregar_cliente(cliente1)
cafeteria.agregar_cliente(cliente2)

#productos
producto1 = Producto("Pan artesanal (concha)", 12)
producto2 = Producto("Matcha latte", 30)

cafeteria.agregar_producto(producto1)
cafeteria.agregar_producto(producto2)

#pedidos
pedido1= Pedido(cliente1)
pedido1.agregarproducto(producto1)
pedido1.agregarproducto(producto2)

pedido2 = Pedido(cliente2)
pedido2.agregarproducto(producto1)
pedido2.agregarproducto(producto2)

cafeteria.agregar_pedido(pedido1)
cafeteria.agregar_pedido(pedido2)

cafeteria.mostrarpedidos()
