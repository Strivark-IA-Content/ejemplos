"""Cuenta quién hace más peticiones, agrupando por red. Corre en tu máquina.

Uso: python agrupa.py access.log
Espera que la IP sea lo primero de cada renglón, como en nginx y Apache.
"""
import sys
from collections import Counter, defaultdict
from ipaddress import ip_address, ip_network

# Tamaños de red que vale la pena mirar en cada versión de IP
PREFIJOS = {4: (24, 16), 6: (64, 56, 48)}


def cuenta(renglones):
    peticiones = defaultdict(Counter)  # prefijo -> red -> peticiones
    direcciones = defaultdict(set)     # red -> IP distintas
    for renglon in renglones:
        try:
            ip = ip_address(renglon.split(maxsplit=1)[0])
        except (IndexError, ValueError):
            continue  # renglón vacío o que no empieza con una IP
        for prefijo in PREFIJOS[ip.version]:
            red = ip_network(f"{ip}/{prefijo}", strict=False)
            peticiones[ip.version, prefijo][red] += 1
            direcciones[red].add(ip)
    return peticiones, direcciones


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Uso: python agrupa.py access.log")
    with open(sys.argv[1], encoding="utf-8", errors="replace") as archivo:
        peticiones, direcciones = cuenta(archivo)
    for (version, prefijo), redes in sorted(peticiones.items()):
        print(f"\nIPv{version}, redes /{prefijo}")
        for red, total in redes.most_common(10):
            print(f"  {str(red):28} {total:7} peticiones  {len(direcciones[red]):6} IP distintas")
