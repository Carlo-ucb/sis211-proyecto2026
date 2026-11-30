# demo.py (Ubicado en la raíz del proyecto)
import time
from src.dominio import Platillo, Pedido
from src.gestion import GestionPedidos

def ejecutar_demo():
    print("==================================================")
    print("   DEMO FINAL: GESTIÓN DE PEDIDOS DE RESTAURANTE  ")
    print("==================================================\n")
    
    sistema = GestionPedidos()

    # ---------------------------------------------------------
    print(">>> 1. PRUEBA V1: Menú y Estructuras Simples (Lista/Hash)")
    
    lasaña = Platillo("P01", "Lasaña", 45.0)
    pizza = Platillo("P02", "Pizza", 30.0)
    
    sistema.agregar_platillo_menu(lasaña)
    sistema.agregar_platillo_menu(pizza)
    print(f"Menú registrado: {len(sistema.obtener_menu())} platillos.")

    # Creamos pedidos normales (prioridad 0 por defecto)
    p1 = Pedido("001", "Ana")
    p1.agregar_item(lasaña)
    
    p2 = Pedido("002", "Luis")
    p2.agregar_item(pizza)

    # Se agregan a la cola FIFO y a la tabla Hash
    sistema.agregar_pedido(p1)
    sistema.agregar_pedido(p2)
    
    # Prueba de Tabla Hash (Búsqueda rápida)
    busqueda = sistema.buscar_pedido("002")
    print(f"Buscando pedido '002' (Tabla Hash): Cliente = {busqueda.cliente}, Total = {busqueda.total()}")
    print(f"Pedidos pendientes en Cola FIFO: {sistema.pedidos_pendientes()}\n")


    # ---------------------------------------------------------
    print(">>> 2. PRUEBA V2: Prioridad con Heap (v2)")
    
    # Prioridad menor = más urgente (según tu código)
    p3 = Pedido("003", "Carlos", prioridad=5) # Llegó antes, pero es menos urgente
    p4 = Pedido("004", "María VIP", prioridad=1) # Llegó después, pero es URGENTE
    
    sistema.agregar_pedido(p3)
    sistema.agregar_pedido(p4)
    
    print("Se agregaron pedidos normales y un pedido VIP (prioridad 1).")
    
    # El Heap debe sacar al VIP primero
    pedido_urgente = sistema.atender_por_urgencia()
    print(f"-> Atendiendo por URGENCIA (Heap v2): Pedido {pedido_urgente.codigo} de {pedido_urgente.cliente}")
    
    # La cola FIFO sigue su curso (saltándose el que ya fue atendido por urgencia)
    pedido_fifo = sistema.atender_siguiente()
    print(f"-> Atendiendo por ORDEN DE LLEGADA (Cola v1): Pedido {pedido_fifo.codigo} de {pedido_fifo.cliente}\n")


    # ---------------------------------------------------------
    print(">>> 3. PRUEBA V3: Dependencias de Insumos con Grafo")
    
    # Registramos que la Lasaña necesita Queso y Carne
    sistema.registrar_insumo_de_plato("P01", "Queso")
    sistema.registrar_insumo_de_plato("P01", "Carne")
    sistema.registrar_insumo_de_plato("P01", "Pasta")
    
    # Verificamos qué insumos necesita
    print(f"Insumos para la Lasaña (P01): {sistema.insumos_de_plato('P01')}")
    
    # Caso 1: Tenemos todo
    inventario_completo = ["Queso", "Carne", "Pasta", "Tomate"]
    print(f"¿Podemos armar Lasaña con inventario completo? {sistema.puede_armar_plato('P01', inventario_completo)}")
    
    # Caso 2: Falta un insumo (Caso límite)
    inventario_incompleto = ["Queso", "Pasta"]
    print(f"¿Podemos armar Lasaña si falta la Carne? {sistema.puede_armar_plato('P01', inventario_incompleto)}")
    
    print("\n==================================================")
    print("   FIN DEL DEMO")
    print("==================================================")

if __name__ == "__main__":
    ejecutar_demo()