"""Un tokenizador BPE desde cero: junta, una y otra vez, el par de letras que más se repite.

Uso: python tokenizador.py            (usa un texto de ejemplo)
     python tokenizador.py texto.txt  (usa el tuyo)
"""
import re
import sys
from collections import Counter

EJEMPLO = """el gato come. el gato corre. la gata come y la gata corre.
los gatos comen pescado. las gatas corren en el patio. el pescador pesca.
comer pescado, correr en el patio, pescar en el mar. gatito, gatita, gatitos."""


def aprende(texto, uniones):
    """Devuelve la lista de pares que se unieron, en orden."""
    # El espacio se marca con _ para que el modelo sepa dónde empieza una palabra
    palabras = Counter("_" + p for p in re.findall(r"\w+|[^\w\s]", texto.lower()))
    piezas = {p: list(p) for p in palabras}
    reglas = []
    for _ in range(uniones):
        pares = Counter()
        for palabra, veces in palabras.items():
            for par in zip(piezas[palabra], piezas[palabra][1:]):
                pares[par] += veces
        if not pares:
            break
        # Si hay empate, gana el primero en orden alfabético: así siempre sale igual
        mejor = min(pares, key=lambda par: (-pares[par], par))
        reglas.append((mejor, pares[mejor]))
        piezas = {p: une(lista, mejor) for p, lista in piezas.items()}
    return reglas


def une(lista, par):
    salida, i = [], 0
    while i < len(lista):
        if tuple(lista[i:i + 2]) == par:
            salida.append(par[0] + par[1])
            i += 2
        else:
            salida.append(lista[i])
            i += 1
    return salida


def parte(palabra, reglas):
    lista = list("_" + palabra.lower())
    for par, _ in reglas:
        lista = une(lista, par)
    return lista


def numera(texto, reglas):
    """Le da un número a cada pieza. El 0 se guarda para lo que no conoce."""
    letras = sorted(set(re.sub(r"\s", "", texto.lower())) | {"_"})
    piezas = letras + [a + b for (a, b), _ in reglas]
    return {pieza: n for n, pieza in enumerate(dict.fromkeys(piezas), 1)}


if __name__ == "__main__":
    texto = open(sys.argv[1], encoding="utf-8").read() if len(sys.argv) > 1 else EJEMPLO
    reglas = aprende(texto, 20)
    for n, ((a, b), veces) in enumerate(reglas, 1):
        print(f"{n:2}. {a} + {b} -> {a + b}  ({veces} veces)")
    numeros = numera(texto, reglas)
    # Los tokenizadores reales suelen empezar de bytes, y así nada les queda en 0
    for palabra in ("gato", "gatitos", "pescado", "murciélago"):
        piezas = parte(palabra, reglas)
        print(palabra, "->", piezas, "->", [numeros.get(p, 0) for p in piezas])
