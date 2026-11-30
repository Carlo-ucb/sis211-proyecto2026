# src/gestion.py
# Lógica de gestión de pedidos de restaurante.
# v1: Cola (pendientes), Lista (menu/historial), TablaHash (busqueda por codigo).
# v2: Heap (cola de prioridad para atender por urgencia).

from src.dominio import Pedido
from src.estructuras import Cola, Lista, TablaHash, Heap, Grafo


# class GestionPedidos: Coordina el menú, pedidos, atención (FIFO y urgencia), historial y dependencias de insumos.
class GestionPedidos:
    def __init__(self):
        # Inicializa las estructuras de v1, v2 y v3 dentro de la gestión
        # --- v1 ---
        self.pendientes = Cola()           # familia: cola
        self.historial = Lista()           # familia: lista
        self.menu = Lista()                # familia: lista
        self.indice_pedidos = TablaHash()  # familia: tabla hash
        # --- v2 ---
        self.cola_prioridad = Heap()       # familia: heap
    # --- v3 ---
        self.grafo_platos = Grafo()        # familia: grafo
    # --- Menu (v1) ---
    def agregar_platillo_menu(self, platillo):
        # Agrega un platillo a la lista del menú
        self.menu.agregar(platillo)

    def obtener_menu(self):
        # Devuelve todos los platillos del menú
        return self.menu.todos()

    # --- Pedidos (v1 + v2) ---
    def agregar_pedido(self, pedido):
        # Bloquea códigos duplicados y registra el pedido en el índice hash, cola FIFO y heap de urgencia
        if self.indice_pedidos.existe(pedido.codigo):
            raise ValueError(f"Ya existe un pedido con código {pedido.codigo}")
        self.indice_pedidos.insertar(pedido.codigo, pedido)
        self.pendientes.encolar(pedido)                          # v1: FIFO
        self.cola_prioridad.insertar(pedido, pedido.prioridad)   # v2: urgencia

    def atender_siguiente(self):
        """v1: atiende el pedido que llegó primero (FIFO).
        Salta los pedidos que ya fueron atendidos por urgencia."""
        # Extrae por orden de llegada y marca como listo el primer pedido que aún no esté listo
        while True:
            pedido = self.pendientes.desencolar()
            if pedido is None:
                return None
            if pedido.estado != "listo":
                pedido.marcar_listo()
                self.historial.agregar(pedido)
                return pedido

    def atender_por_urgencia(self):
        """v2: atiende el pedido más urgente (menor prioridad numérica).
        Si la cola de prioridad está vacía, retorna None."""
        # Extrae el de menor prioridad numérica y lo marca como listo si aún no lo estaba
        while True:
            pedido = self.cola_prioridad.extraer()
            if pedido is None:
                return None
            if pedido.estado != "listo":
                pedido.marcar_listo()
                self.historial.agregar(pedido)
                return pedido

    def buscar_pedido(self, codigo):
        # Busca y retorna un pedido por su código en la tabla hash
        return self.indice_pedidos.buscar(codigo)

    def obtener_historial(self):
        # Retorna la lista de pedidos ya atendidos
        return self.historial.todos()

    def pedidos_pendientes(self):
        # Retorna cuántos elementos quedan en la cola FIFO de pendientes
        return self.pendientes.tamano()

    # --- v2 ---
    def pedidos_prioritarios(self):
        """Cuántos pedidos hay en la cola de prioridad."""
        # Retorna el tamaño actual del heap de prioridades
        return self.cola_prioridad.tamano()

    def proximo_urgente(self):
        """Mira el pedido más urgente sin atenderlo."""
        # Consulta el elemento de menor prioridad sin extraerlo
        return self.cola_prioridad.ver_primero()
    
    # --- v3: grafo plato -> insumo ---
    @staticmethod
    def _nodo_plato(codigo):
        # Genera el identificador de nodo para un plato
        return ("plato", codigo)

    @staticmethod
    def _nodo_insumo(codigo):
        # Genera el identificador de nodo para un insumo
        return ("insumo", codigo)

    def registrar_insumo_de_plato(self, plato_codigo, insumo_codigo):
        """
        Registra que un plato requiere un insumo.
        El grafo es dirigido: plato -> insumo.
        Un mismo insumo puede apuntar desde varios platos.
        """
        # Agrega la arista dirigida desde el plato hacia el insumo
        self.grafo_platos.agregar_arista(
            self._nodo_plato(plato_codigo),
            self._nodo_insumo(insumo_codigo),
        )

    def insumos_de_plato(self, plato_codigo):
        """Insumos alcanzables desde un plato."""
        # Obtiene y devuelve los códigos de insumos alcanzables desde el plato
        nodo_plato = self._nodo_plato(plato_codigo)
        return [
            nodo[1]
            for nodo in self.grafo_platos.alcanzables(nodo_plato)
            if nodo[0] == "insumo"
        ]

    def puede_armar_plato(self, plato_codigo, insumos_disponibles):
        """
        True si todos los insumos requeridos por el plato están disponibles.
        Si el plato no está registrado, retorna False.
        Si el plato está registrado y no requiere insumos, retorna True.
        """
        # Verifica si el plato existe y si todos sus insumos requeridos están en disponibles
        nodo_plato = self._nodo_plato(plato_codigo)

        if not self.grafo_platos.existe_nodo(nodo_plato):
            return False

        requeridos = {
            nodo[1]
            for nodo in self.grafo_platos.alcanzables(nodo_plato)
            if nodo[0] == "insumo"
        }

        disponibles = set(insumos_disponibles or [])
        return requeridos.issubset(disponibles)

    def platos_que_usan(self, insumo_codigo):
        """
        Platos que usan un insumo.
        Sirve para mostrar que un insumo puede tener más de un plato padre.
        """
        # Devuelve los códigos de platos que apuntan hacia el insumo dado
        nodo_insumo = self._nodo_insumo(insumo_codigo)
        return [
            nodo[1]
            for nodo in self.grafo_platos.predecesores(nodo_insumo)
            if nodo[0] == "plato"
        ]