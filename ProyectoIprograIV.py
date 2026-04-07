from datetime import date

class Plato:
    """Gestiona la informacion individual de la comida."""
    def __init__(self, nombre: str, precio_base: float, es_vegetariano: bool):
        self.nombre = nombre
        self._precio_base = precio_base  # Encapsulamiento del dato
        self.es_vegetariano = es_vegetariano

    def precio(self) -> float:
        # Acceso basado en comportamiento
        return self._precio_base

    def descripcion_detallada(self) -> str:
        # SRP: Logica de presentacion separada
        tipo = "Vegetariano" if self.es_vegetariano else "Estandar"
        return f"{self.nombre} ({tipo}) - ${self.precio()}"


class MenuDia:
    """Organiza la oferta gastronomica de una fecha."""
    def __init__(self, fecha: date):
        self.fecha = fecha
        self._opciones = []  # Estructura interna oculta

    def agregar_plato(self, plato: Plato):
        self._opciones.append(plato)

    def _aislar_seleccion(self, condicion) -> list:
        # Wrapper para aislar la busqueda en la estructura de datos
        return [plato for plato in self._opciones if condicion(plato)]

    def seleccionar_opcion(self, prefiere_vegetariano: bool) -> Plato:
        resultados = self._aislar_seleccion(lambda p: p.es_vegetariano == prefiere_vegetariano)
        return resultados[0] if resultados else None

    def consultar_disponibilidad(self) -> str:
        disponibles = "\n".join([p.descripcion_detallada() for p in self._opciones])
        return f"--- Menú {self.fecha} ---\n{disponibles}"


class Comensal:
    """Administra el perfil y elegibilidad del usuario."""
    def __init__(self, id_estudiante: str, tipo_perfil: str, tipo_subsidio: str):
        self.id_estudiante = id_estudiante
        self.tipo_perfil = tipo_perfil
        self.tipo_subsidio = tipo_subsidio

    def calcular_descuento(self, valor_plato: float) -> float:
        # Aislamiento de lógica matematica ("scary math")
        if self.tipo_perfil == "estudiante":
            descuentos = {"A": 0.80, "B": 0.50, "C": 0.20}
            return valor_plato * descuentos.get(self.tipo_subsidio, 0.0)
        elif self.tipo_perfil == "administrativo":
            return valor_plato * 0.10
        return 0.0


class ProcesadorVenta:
    """Coordina transacciones y reportes."""
    def __init__(self):
        self._historial_ventas = []

    def validar_pago(self, monto: float) -> bool:
        # Aislamiento de servicio externo (ej: tesoreria)
        return True

    def generar_tiquete(self, comensal: Comensal, plato: Plato) -> str:
        # Inyeccin de dependencias (recibe objetos instanciados)
        precio_base = plato.precio()
        descuento = comensal.calcular_descuento(precio_base)
        total = precio_base - descuento

        if self.validar_pago(total):
            self._historial_ventas.append(total)
            return self._formatear_recibo(comensal, plato, precio_base, descuento, total)
        return "Error en pago."

    def _formatear_recibo(self, comensal, plato, base, desc, total) -> str:
        # SRP: logica de presentacion del recibo
        return (f"Tiquete | ID: {comensal.id_estudiante} | Plato: {plato.nombre} | "
                f"Base: ${base} | Desc: -${desc} | Total: ${total}")

    def generar_reporte_dia(self) -> str:
        # SRP: logica de presentacion del reporte
        return (f"Reporte: {len(self._historial_ventas)} platos | "
                f"Recaudo: ${sum(self._historial_ventas)}")


# ==========================================
#===========================================
# SIMULACION DEL SISTEMA
# ==========================================
#==========================================
if __name__ == "__main__":
    menu_hoy = MenuDia(fecha=date.today())
    menu_hoy.agregar_plato(Plato("Bandeja Paisa", 10000, False))
    menu_hoy.agregar_plato(Plato("Ensalada Rusa", 9000, True))

    estudiante = Comensal("1001", "estudiante", "A")
    plato_elegido = menu_hoy.seleccionar_opcion(prefiere_vegetariano=True)

    caja = ProcesadorVenta()
    print(caja.generar_tiquete(estudiante, plato_elegido))
    print(caja.generar_reporte_dia())
