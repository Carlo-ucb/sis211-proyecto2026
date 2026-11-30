# src/estructuras.py
# Estructuras simples para v1.
# Familias: cola, lista, tabla hash.
# v1: cola, lista, tabla hash.
# v2: se agrega heap (cola de prioridad).


# class Cola: Estructura FIFO donde el primer elemento en entrar es el primero en salir (usada para pedidos por orden de llegada).
class Cola:
    def __init__(self):
        # Crea una lista interna vacía donde se formarán los elementos
        self._datos = []

    def encolar(self, item):
        # Agrega item al final de datos
        self._datos.append(item)

    def desencolar(self):
        # Saca y devuelve el primer elemento de datos; si está vacía, devuelve None
        if self.esta_vacia():
            return None
        return self._datos.pop(0)

    def frente(self):
        # Muestra el primer elemento de datos sin sacarlo; si está vacía, devuelve None
        if self.esta_vacia():
            return None
        return self._datos[0]

    def esta_vacia(self):
        # Devuelve True si no hay elementos en datos, o False si hay al menos uno
        return len(self._datos) == 0

    def tamano(self):
        # Devuelve la cantidad total de elementos en datos
        return len(self._datos)

    def __len__(self):
        # Permite consultar el tamaño usando len(cola)
        return len(self._datos)


# class Lista: Estructura secuencial simple usada para almacenar el menú e historial en orden.
class Lista:
    def __init__(self):
        # Crea una lista interna vacía para guardar elementos en orden
        self._datos = []

    def agregar(self, item):
        # Agrega item al final de datos
        self._datos.append(item)

    def obtener(self, indice):
        # Devuelve el elemento ubicado en la posición indice, o None si el índice no existe
        if 0 <= indice < len(self._datos):
            return self._datos[indice]
        return None

    def todos(self):
        # Devuelve una copia completa de todos los elementos guardados en datos
        return list(self._datos)

    def esta_vacia(self):
        # Devuelve True si datos no tiene elementos
        return len(self._datos) == 0

    def tamano(self):
        # Devuelve cuántos elementos hay en datos
        return len(self._datos)

    def __len__(self):
        # Permite consultar la cantidad de elementos con len(lista)
        return len(self._datos)

    def __iter__(self):
        # Permite recorrer todos los elementos de datos con un ciclo for
        return iter(self._datos)


# class TablaHash: Estructura clave -> valor usada para encontrar pedidos al instante por su código.
class TablaHash:
    def __init__(self):
        # Crea un diccionario interno vacío para asociar cada clave con su valor
        self._datos = {}

    def insertar(self, clave, valor):
        # Guarda valor dentro de datos asociado a su clave
        self._datos[clave] = valor

    def buscar(self, clave):
        # Busca y devuelve el valor de clave en datos, o None si no existe
        return self._datos.get(clave)

    def eliminar(self, clave):
        # Borra clave de datos y devuelve True si existía, o False si no estaba
        if clave in self._datos:
            del self._datos[clave]
            return True
        return False

    def existe(self, clave):
        # Devuelve True si clave ya está registrada en datos
        return clave in self._datos

    def tamano(self):
        # Devuelve la cantidad de pares clave-valor guardados en datos
        return len(self._datos)

    def __len__(self):
        # Permite consultar la cantidad de registros con len(tabla)
        return len(self._datos)


# class Heap: Cola de prioridad (min-heap) que mantiene siempre arriba el pedido más urgente (menor número).
class Heap:
    def __init__(self):
        # Crea una lista interna vacía donde se guardan tuplas (prioridad, item)
        self._datos = []

    def insertar(self, item, prioridad):
        # Agrega (prioridad, item) a datos y lo sube hasta su posición correcta
        self._datos.append((prioridad, item))
        self._flotar(len(self._datos) - 1)

    def extraer(self):
        # Saca y devuelve el item más urgente (menor prioridad); devuelve None si está vacío
        if not self._datos:
            return None
        if len(self._datos) == 1:
            return self._datos.pop()[1]
        self._datos[0], self._datos[-1] = self._datos[-1], self._datos[0]
        _, item = self._datos.pop()
        self._hundir(0)
        return item

    def ver_primero(self):
        # Devuelve el item más urgente sin sacarlo de datos; None si está vacío
        if not self._datos:
            return None
        return self._datos[0][1]

    def esta_vacio(self):
        # Devuelve True si no hay elementos en datos
        return len(self._datos) == 0

    def tamano(self):
        # Devuelve cuántos elementos hay actualmente en datos
        return len(self._datos)

    def _flotar(self, i):
        # Sube el elemento de la posición i intercambiándolo con su padre mientras sea más urgente
        while i > 0:
            padre = (i - 1) // 2
            if self._datos[i][0] < self._datos[padre][0]:
                self._datos[i], self._datos[padre] = self._datos[padre], self._datos[i]
                i = padre
            else:
                break

    def _hundir(self, i):
        # Baja el elemento de la posición i intercambiándolo con su hijo menor hasta ordenar el heap
        n = len(self._datos)
        while True:
            izq = 2 * i + 1
            der = 2 * i + 2
            menor = i
            if izq < n and self._datos[izq][0] < self._datos[menor][0]:
                menor = izq
            if der < n and self._datos[der][0] < self._datos[menor][0]:
                menor = der
            if menor == i:
                break
            self._datos[i], self._datos[menor] = self._datos[menor], self._datos[i]
            i = menor


# class Grafo: Grafo dirigido con lista de adyacencia usado para conectar platos con sus insumos requeridos.
class Grafo:
    def __init__(self):
        # Crea un diccionario vacío donde cada nodo guarda la lista de nodos a los que apunta
        self._adyacencia = {}

    def agregar_nodo(self, nodo):
        # Registra nodo en el grafo si aún no existe
        if nodo not in self._adyacencia:
            self._adyacencia[nodo] = []
        return self

    def agregar_arista(self, origen, destino):
        # Crea una conexión dirigida desde origen hacia destino (registrando ambos nodos si faltan)
        self.agregar_nodo(origen)
        self.agregar_nodo(destino)
        if destino not in self._adyacencia[origen]:
            self._adyacencia[origen].append(destino)

    def existe_nodo(self, nodo):
        # Devuelve True si nodo está registrado en el grafo
        return nodo in self._adyacencia

    def vecinos(self, nodo):
        # Devuelve la lista de nodos conectados directamente desde nodo
        return list(self._adyacencia.get(nodo, []))

    def nodos(self):
        # Devuelve todos los nodos registrados en el grafo
        return list(self._adyacencia.keys())

    def esta_vacio(self):
        # Devuelve True si el grafo no tiene ningún nodo
        return len(self._adyacencia) == 0

    def tamano(self):
        # Devuelve la cantidad total de nodos en el grafo
        return len(self._adyacencia)

    def __len__(self):
        # Permite consultar la cantidad de nodos con len(grafo)
        return len(self._adyacencia)

    def alcanzables(self, origen):
        # Recorre el grafo desde origen y devuelve todos los nodos a los que se puede llegar sin repetir visitas
        if origen not in self._adyacencia:
            return []

        visitados = set()
        pila = [origen]

        while pila:
            actual = pila.pop()
            for vecino in self._adyacencia.get(actual, []):
                if vecino not in visitados:
                    visitados.add(vecino)
                    pila.append(vecino)

        visitados.discard(origen)
        return list(visitados)

    def hay_camino(self, origen, destino):
        # Devuelve True si existe alguna ruta dirigida desde origen hasta destino
        if origen not in self._adyacencia or destino not in self._adyacencia:
            return False
        if origen == destino:
            return True

        visitados = set()
        pila = [origen]

        while pila:
            actual = pila.pop()
            if actual == destino:
                return True
            if actual in visitados:
                continue

            visitados.add(actual)
            for vecino in self._adyacencia.get(actual, []):
                if vecino not in visitados:
                    pila.append(vecino)

        return False

    def predecesores(self, nodo):
        # Devuelve todos los nodos que tienen una flecha apuntando hacia nodo
        return [
            origen
            for origen, vecinos in self._adyacencia.items()
            if nodo in vecinos
        ]