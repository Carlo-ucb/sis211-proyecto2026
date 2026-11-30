# src/dominio.py
# Clases del dominio: Gestión de pedidos de restaurante.
# Aquí NO se implementan cola, lista ni hash. 

# Clase donde se define un platillo del menú con su código, nombre y precio.
class Platillo:
    
    def __init__(self, codigo, nombre, precio):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = float(precio)

    def __repr__(self): 
        return f"Platillo({self.codigo!r}, {self.nombre!r}, {self.precio})"

# Clase donde se modela la orden de un cliente, sus platillos, estado y urgencia.
class Pedido:
    # Crea un pedido nuevo con código, cliente, lista vacía de platillos, estado 'pendiente' y prioridad
    def __init__(self, codigo, cliente, prioridad = 0):
        self.codigo = codigo
        self.cliente = cliente
        self.items = []  # lista de Platillo
        self.estado = "pendiente"
        self.prioridad = prioridad  # v2: menor número = más urgente

# Agrega un platillo a la lista de items del pedido
    def agregar_item(self, platillo):
        self.items.append(platillo)
# Suma y devuelve el precio total de todos los platillos agregados al pedido
    def total(self):
        return sum(item.precio for item in self.items)
# Cambia el estado del pedido de 'pendiente' a 'listo'
    def marcar_listo(self):
        self.estado = "listo"
# Da resumen con el codigo, cliente y estado actual del pedido
        return f"Pedido({self.codigo!r}, {self.cliente!r}, estado={self.estado!r})"