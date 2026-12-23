# Límite de peticiones con una cubeta de fichas (token bucket).
# Cada petición gasta una ficha. La cubeta se recarga poco a poco.
import math
import time


class Cubeta:
    def __init__(self, cap, recarga):
        self.cap = cap            # cuántas peticiones aguanta de golpe
        self.recarga = recarga    # cuántas fichas vuelven por segundo
        self.fichas = cap         # empieza llena
        self.antes = time.monotonic()

    def pasa(self):
        # Primero se agregan las fichas que volvieron desde la última vez
        ahora = time.monotonic()
        t = ahora - self.antes
        self.antes = ahora
        self.fichas = min(self.cap,
            self.fichas + t * self.recarga)
        # Sin fichas, la petición no pasa
        if self.fichas < 1:
            return False
        self.fichas -= 1
        return True


cubetas = {}   # una cubeta por usuario


def revisa(usuario):
    """Regresa el código HTTP y los encabezados que tu API debe contestar."""
    c = cubetas.setdefault(usuario, Cubeta(cap=10, recarga=1))
    if c.pasa():
        return 200, {}
    # Segundos que faltan para la siguiente ficha
    falta = math.ceil((1 - c.fichas) / c.recarga)
    return 429, {"Retry-After": str(falta)}
