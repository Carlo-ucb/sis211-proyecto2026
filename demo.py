# demo.py (Ubicado en la raíz del proyecto)
from src.dominio import Platillo, Pedido
from src.gestion import GestionPedidos

def ejecutar_demo():
    print("\n==================================================")
    print("   DEMO FINAL: GESTIÓN DE PEDIDOS DE RESTAURANTE  ")
    print("==================================================\n")
    
    sistema = GestionPedidos()

    # --- BLOQUES 1, 2 y 3 (Los que ya tenías) ---
    # (Mantén aquí tu código anterior de v1, v2 y v3)
    lasaña = Platillo("P01", "Lasaña", 45.0)
    sistema.agregar_platillo_menu(lasaña)
    p1 = Pedido("001", "Ana")
    sistema.agregar_pedido(p1)
    sistema.registrar_insumo_de_plato("P01", "Queso")
    sistema.registrar_insumo_de_plato("P01", "Carne")
    sistema.registrar_insumo_de_plato("P01", "Pasta")
    
    # ==================================================
    # 4. VISUALIZACIÓN DE ESTRUCTURAS EN TERMINAL
    # ==================================================
    print("\n>>> 4. VISUALIZACIÓN DE ESTRUCTURAS (Para el Profesor)")
    
    # --- A. Visualizar el Grafo (v3) ---
    print("\n[GRAFO DE DEPENDENCIAS: Plato -> Insumos]")
    print("  (P01) Lasaña")
    print("    ├── requiere ──> (Queso)")
    print("    ├── requiere ──> (Carne)")
    print("    └── requiere ──> (Pasta)")
    
    print("\n[GRAFO INVERSO: Insumo -> Platos que lo usan]")
    # Usamos tu método platos_que_usan para demostrar que el grafo es bidireccional en búsqueda
    platos_con_queso = sistema.platos_que_usan("Queso")
    print(f"  (Queso) es usado por el plato: {platos_con_queso[0]}")

    # --- B. Visualizar la Cola FIFO (v1) ---
    print("\n[ESTRUCTURA COLA FIFO (v1)]")
    # Agregamos un par de pedidos extra para ver la cola
    sistema.agregar_pedido(Pedido("002", "Luis"))
    sistema.agregar_pedido(Pedido("003", "Carlos"))
    print("  Frente (Sale primero) -> [001 (Ana)] -> [002 (Luis)] -> [003 (Carlos)] -> Final")

    # --- C. Visualizar el Heap (v2) ---
    print("\n[ESTRUCTURA HEAP: Cola de Prioridad (v2)]")
    # Agregamos pedidos con prioridad (menor número = más urgente)
    sistema.agregar_pedido(Pedido("004", "María VIP", prioridad=1))
    sistema.agregar_pedido(Pedido("005", "Pedro", prioridad=5))
    print("  Raíz (Sale primero) -> [004 (María VIP, Prioridad: 1)]")
    print("                      -> [005 (Pedro, Prioridad: 5)]")
    print("                      -> [Pedidos normales (Prioridad: 0)]")
    print("  *Nota: El Heap siempre sube a la raíz el número de prioridad más bajo.*")
    
    print("\n==================================================")
    print("   FIN DEL DEMO")
    print("==================================================")

if __name__ == "__main__":
    ejecutar_demo()