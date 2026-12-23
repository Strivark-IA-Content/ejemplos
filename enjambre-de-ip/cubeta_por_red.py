"""Dos cubetas: una por IP y otra por red. Sin librerías externas.

Pasa solo quien tiene ficha en las dos. Los números son de ejemplo:
mide tu tráfico normal antes de elegir los tuyos.
"""
from ipaddress import ip_address, ip_network


def red_de(ip):
    """Devuelve el vecindario de una IP: /24 en IPv4, /64 en IPv6."""
    dir_ = ip_address(ip)
    # Una IPv4 puede venir escrita como IPv6 (::ffff:1.2.3.4)
    if dir_.version == 6 and dir_.ipv4_mapped:
        dir_ = dir_.ipv4_mapped
    prefijo = 24 if dir_.version == 4 else 64
    return str(ip_network(f"{dir_}/{prefijo}", strict=False))


class Cubetas:
    def __init__(self, capacidad, recarga):
        self.capacidad, self.recarga = capacidad, recarga
        # llave -> (fichas, último momento)
        # OJO: esta tabla crece sin límite. En producción ponle tope y caducidad
        # (por ejemplo, con Redis), o el enjambre te llena la memoria.
        self.datos = {}

    def fichas(self, llave, ahora):
        fichas, antes = self.datos.get(llave, (self.capacidad, ahora))
        return min(self.capacidad, fichas + (ahora - antes) * self.recarga)

    def gasta(self, llave, ahora):
        self.datos[llave] = (self.fichas(llave, ahora) - 1, ahora)


class Limite:
    def __init__(self, por_ip=(10, 1), por_red=(60, 5), usar_red=True):
        self.ip, self.red = Cubetas(*por_ip), Cubetas(*por_red)
        self.usar_red = usar_red

    def pasa(self, ip, ahora):
        red = red_de(ip)
        if self.ip.fichas(ip, ahora) < 1:
            return False
        if self.usar_red and self.red.fichas(red, ahora) < 1:
            return False
        self.ip.gasta(ip, ahora)
        if self.usar_red:
            self.red.gasta(red, ahora)
        return True


if __name__ == "__main__":
    # 200 direcciones, 5 peticiones cada una, todas en el mismo segundo
    casos = {
        "misma red /24": [f"203.0.113.{n}" for n in range(1, 201)],
        "misma red /64": [f"2001:db8:0:1::{n:x}" for n in range(1, 201)],
        # Aquí el límite por red ya no alcanza: cada una viene de otra red
        "200 redes distintas": [f"10.0.{n}.7" for n in range(1, 201)],
    }
    for nombre, ips in casos.items():
        for usar in (False, True):
            lim = Limite(usar_red=usar)
            ok = sum(lim.pasa(ip, 0.0) for _ in range(5) for ip in ips)
            print(f"{nombre:22} {'IP + red' if usar else 'solo IP':9} pasan {ok:4} de {5*len(ips)}")
    # El vecino inocente: misma red que el enjambre, una sola petición
    lim = Limite()
    for _ in range(5):
        for ip in casos["misma red /24"]:
            lim.pasa(ip, 0.0)
    print("vecino de la misma red:", "pasa" if lim.pasa("203.0.113.250", 0.0) else "429")
    print("persona de otra red:   ", "pasa" if lim.pasa("198.51.100.9", 0.0) else "429")
