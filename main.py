# Árbol Binario de Búsqueda para Registro Civil - OnlineGDB
# Clave de ordenamiento: DNI (int)
# Autor: Estudiante 1 - Modelado y Estructura

class NodoVaron:
    def __init__(self, dni, apellido, nombre, estado_civil):
        self.dni = dni
        self.apellido = apellido
        self.nombre = nombre
        self.estado_civil = estado_civil
        self.izquierdo = None
        self.derecho = None


class ArbolVarones:
    def __init__(self):
        self.raiz = None

    # Inserta un nuevo varón en el árbol según su DNI
    def insertar(self, dni, apellido, nombre, estado_civil):
        nuevo = NodoVaron(dni, apellido, nombre, estado_civil)
        if not self.raiz:
            self.raiz = nuevo
        else:
            self._insertar_recursivo(self.raiz, nuevo)

    def _insertar_recursivo(self, actual, nuevo):
        if nuevo.dni < actual.dni:
            if actual.izquierdo is None:
                actual.izquierdo = nuevo
            else:
                self._insertar_recursivo(actual.izquierdo, nuevo)
        elif nuevo.dni > actual.dni:
            if actual.derecho is None:
                actual.derecho = nuevo
            else:
                self._insertar_recursivo(actual.derecho, nuevo)

    # Busca un varón por DNI
    def buscar(self, dni):
        return self._buscar_recursivo(self.raiz, dni)

    def _buscar_recursivo(self, actual, dni):
        if actual is None:
            return None
        if actual.dni == dni:
            return actual
        elif dni < actual.dni:
            return self._buscar_recursivo(actual.izquierdo, dni)
        else:
            return self._buscar_recursivo(actual.derecho, dni)

    # Elimina un nodo según su DNI
    def eliminar(self, dni):
        self.raiz = self._eliminar_recursivo(self.raiz, dni)

    def _eliminar_recursivo(self, nodo, dni):
        if nodo is None:
            return nodo
        if dni < nodo.dni:
            nodo.izquierdo = self._eliminar_recursivo(nodo.izquierdo, dni)
        elif dni > nodo.dni:
            nodo.derecho = self._eliminar_recursivo(nodo.derecho, dni)
        else:
            # Caso 1: sin hijos
            if nodo.izquierdo is None and nodo.derecho is None:
                return None
            # Caso 2: un solo hijo
            elif nodo.izquierdo is None:
                return nodo.derecho
            elif nodo.derecho is None:
                return nodo.izquierdo
            # Caso 3: dos hijos
            sucesor = self._minimo(nodo.derecho)
            nodo.dni = sucesor.dni
            nodo.apellido = sucesor.apellido
            nodo.nombre = sucesor.nombre
            nodo.estado_civil = sucesor.estado_civil
            nodo.derecho = self._eliminar_recursivo(nodo.derecho, sucesor.dni)
        return nodo

    def _minimo(self, nodo):
        while nodo.izquierdo:
            nodo = nodo.izquierdo
        return nodo

    # Recorre el árbol en orden creciente de DNI
    def recorrer_inorden(self):
        print("\nListado de varones (ordenado por DNI):")
        self._recorrer_inorden_rec(self.raiz)

    def _recorrer_inorden_rec(self, nodo):
        if nodo:
            self._recorrer_inorden_rec(nodo.izquierdo)
            print(f"DNI: {nodo.dni} | {nodo.nombre} {nodo.apellido} | Estado civil: {nodo.estado_civil}")
            self._recorrer_inorden_rec(nodo.derecho)


# Sección principal (se ejecuta al correr en OnlineGDB)
# ------------------------------

registro = ArbolVarones()

# Cargar algunos datos de ejemplo
registro.insertar(45, "Lewis", "Rafael", "soltero")
registro.insertar(28, "Antinori", "Alexander De Jesús", "casado")
registro.insertar(60, "Loaisa", "Orlang", "soltero")
registro.insertar(18, "Bartolo", "Pedro", "soltero")
registro.insertar(70, "López", "Miguel", "casado")

# Mostrar el árbol inicial
registro.recorrer_inorden()

# Buscar un registro
print("\nBuscando varón con DNI 28:")
persona = registro.buscar(28)
if persona:
    print(f"Encontrado: {persona.nombre} {persona.apellido}, Estado civil: {persona.estado_civil}")
else:
    print("No se encontró el DNI especificado.")

# Eliminar un varón
print("\nEliminando varón con DNI 60...")
registro.eliminar(60)

# Mostrar árbol actualizado
registro.recorrer_inorden()