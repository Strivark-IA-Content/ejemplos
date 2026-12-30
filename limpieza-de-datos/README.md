# Limpieza de datos para entrenar una IA

Capítulo 1 de la serie «Cómo se hace una IA». Antes de aprender, los textos de internet pasan por varias cribas.

```
python limpia.py
```

Sin instalar nada. Entran 12 páginas inventadas y quedan 4: salen 3 sin contenido, 2 de spam y 3 copias. Los correos se tapan.

**Qué hace cada criba**

| Criba | Cómo decide |
|---|---|
| Sin contenido | menos de 12 palabras |
| Spam | más de la mitad de las palabras son repetidas |
| Copias | comparte más de 80 % de sus grupos de tres palabras con otra página |

Los límites son de ejemplo. Muévelos y mira qué se pierde: las cribas también tiran textos buenos.

**Qué le falta para usarse en grande:** sacar el texto de las páginas web, reconocer el idioma, comparar copias sin revisar todas contra todas (MinHash) y tapar más datos personales, no solo correos.

Para leer más: [FineWeb](https://arxiv.org/abs/2406.17557), un conjunto público de 15 billones de tokens que explica cada paso, y [Dodge y otros, 2021](https://arxiv.org/abs/2104.08758), sobre lo que los filtros tiran de más.
