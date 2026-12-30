"""Una limpieza de datos en chiquito, como la que se hace antes de entrenar una IA de texto.

Uso: python limpia.py
Las páginas son inventadas. Los límites también: en la vida real se eligen midiendo.
"""
import re

PAGINAS = [
    "Inicio | Productos | Contacto | Aviso de privacidad",
    "El maíz se cuece con cal y se deja reposar toda la noche. Al otro día se lava y se muele: así sale la masa.",
    "El maíz se cuece con cal y se deja reposar toda la noche. Al otro día se lava y se muele: así sale la masa!!",
    "GANA DINERO YA!!! CLIC AQUÍ!!! GANA DINERO YA!!! CLIC AQUÍ!!! GANA DINERO YA!!! CLIC AQUÍ!!!",
    "Para pedir informes del curso de costura escribe a ana@ejemplo.com. Las clases son los martes y empiezan a las cinco.",
    "La luna tarda unos 27 días en dar una vuelta a la Tierra. Siempre vemos la misma cara porque gira al mismo ritmo.",
    "404. Página no encontrada",
    "barato barato zapatos barato comprar zapatos barato zapatos oferta barato zapatos barato oferta zapatos barato",
    "La luna tarda unos 27 días en dar una vuelta a la tierra. Siempre vemos la misma cara, porque gira al mismo ritmo.",
    "Un árbol de aguacate injertado empieza a dar fruta en tres o cuatro años; uno de semilla puede tardar más de siete.",
    "Aceptar cookies. Rechazar cookies. Configurar.",
    "El maíz se cuece con cal y se deja reposar toda la noche. Al otro día se lava y se muele: así sale la masa.",
]


def palabras(texto):
    return re.findall(r"\w+", texto.lower())


def corta(texto):
    """Menús, errores y avisos: casi no traen texto."""
    return len(palabras(texto)) < 12


def spam(texto):
    """Repite las mismas palabras una y otra vez."""
    lista = palabras(texto)
    return len(set(lista)) / len(lista) < 0.5


def parecido(a, b):
    """Qué tanto comparten dos textos, de 0 a 1, comparando grupos de tres palabras."""
    def grupos(texto):
        p = palabras(texto)
        return {tuple(p[i:i + 3]) for i in range(len(p) - 2)}
    ga, gb = grupos(a), grupos(b)
    return len(ga & gb) / len(ga | gb)


def tapa_datos(texto):
    return re.sub(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+", "[correo]", texto)


def limpia(paginas):
    fuera = {"sin contenido": 0, "spam": 0, "copias": 0}
    quedan = []
    for texto in paginas:
        if corta(texto):
            fuera["sin contenido"] += 1
        elif spam(texto):
            fuera["spam"] += 1
        elif any(parecido(texto, otro) > 0.8 for otro in quedan):
            fuera["copias"] += 1
        else:
            quedan.append(tapa_datos(texto))
    return quedan, fuera


if __name__ == "__main__":
    quedan, fuera = limpia(PAGINAS)
    print(f"Entraron {len(PAGINAS)} páginas")
    for motivo, cuantas in fuera.items():
        print(f"  fuera por {motivo}: {cuantas}")
    print(f"Quedan {len(quedan)}:")
    for texto in quedan:
        print("  -", texto)
