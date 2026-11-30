# Un caso límite (vacío, no encontrado o duplicado).
# Completen el lunes 14; hoy solo el README.


# tests/test_limites.py
import pytest

from src.dominio import Pedido
from src.gestion import GestionPedidos


# Comprueba qué ocurre al intentar atender un pedido cuando no hay ninguno pendiente en la cola FIFO.
def test_atender_cola_vacia_retorna_none():
    gestion = GestionPedidos()
    assert gestion.atender_siguiente() is None


# Comprueba que buscar un código de pedido que no existe devuelve None en vez de fallar.
def test_buscar_pedido_inexistente_retorna_none():
    gestion = GestionPedidos()
    assert gestion.buscar_pedido(999) is None


# Comprueba que el sistema rechaza registrar dos pedidos distintos con el mismo código lanzando ValueError.
def test_no_permite_pedido_duplicado():
    gestion = GestionPedidos()
    pedido = Pedido(1, "Ana")
    gestion.agregar_pedido(pedido)

    with pytest.raises(ValueError):
        gestion.agregar_pedido(Pedido(1, "Luis"))

# --- v2: heap / urgencia ---

# Comprueba que atender por urgencia cuando el heap está vacío devuelve None sin lanzar error.
def test_atender_por_urgencia_vacio_retorna_none():
    """Caso límite v2: no hay pedidos en la cola de prioridad."""
    gestion = GestionPedidos()
    assert gestion.atender_por_urgencia() is None


# Comprueba que el heap extrae los pedidos ordenados de menor a mayor número de prioridad (1 -> 3 -> 5).
def test_atender_por_urgencia_extrae_el_mas_urgente():
    """v2: prioridad 1 sale antes que prioridad 5."""
    gestion = GestionPedidos()
    gestion.agregar_pedido(Pedido(1, "Ana", prioridad=5))
    gestion.agregar_pedido(Pedido(2, "Luis", prioridad=1))
    gestion.agregar_pedido(Pedido(3, "Eva", prioridad=3))

    urgente = gestion.atender_por_urgencia()
    assert urgente.codigo == 2  # prioridad 1

    siguiente = gestion.atender_por_urgencia()
    assert siguiente.codigo == 3  # prioridad 3

    ultimo = gestion.atender_por_urgencia()
    assert ultimo.codigo == 1  # prioridad 5

# --- v3: grafo / dependencias plato-insumo ---

# Comprueba que consultar si se puede armar un plato inexistente en el grafo retorna False.
def test_puede_armar_plato_inexistente_retorna_false():
    """Caso límite v3: plato que no está registrado en el grafo."""
    gestion = GestionPedidos()
    assert gestion.puede_armar_plato(999, {"carne", "pan"}) is False


# Comprueba que si falta algún insumo requerido retorna False, y si están todos retorna True.
def test_puede_armar_plato_con_insumo_faltante_retorna_false():
    """Caso límite v3: falta un insumo requerido."""
    gestion = GestionPedidos()
    gestion.registrar_insumo_de_plato(1, "carne")
    gestion.registrar_insumo_de_plato(1, "pan")

    assert gestion.puede_armar_plato(1, {"carne"}) is False
    assert gestion.puede_armar_plato(1, {"carne", "pan"}) is True


# Comprueba que un mismo insumo ("pan") puede ser requerido por más de un plato (estructura de grafo).
def test_un_insumo_puede_ser_usado_por_varios_platos():
    """v3: el grafo no es árbol; un insumo tiene varios platos padre."""
    gestion = GestionPedidos()
    gestion.registrar_insumo_de_plato(1, "pan")
    gestion.registrar_insumo_de_plato(2, "pan")

    assert set(gestion.platos_que_usan("pan")) == {1, 2}


# Comprueba que en un grafo sin nodos no existe ningún camino entre un plato y un insumo.
def test_grafo_vacio_no_tiene_camino():
    """Caso límite v3: grafo vacío, no hay camino."""
    gestion = GestionPedidos()
    assert gestion.grafo_platos.esta_vacio()
    assert gestion.grafo_platos.hay_camino(("plato", 1), ("insumo", "pan")) is False