# Un tokenizador desde cero

Capítulo 2 de la serie «Cómo se hace una IA». La IA no lee letras, lee números. Este programa aprende las piezas (tokens) y le da un número a cada una.

```
python tokenizador.py            # con el texto de ejemplo
python tokenizador.py texto.txt  # con el tuyo
```

Sin instalar nada. Empieza con letras sueltas, busca el par que más se repite, lo pega y vuelve a empezar, 20 veces. Se llama BPE (*byte pair encoding*).

Con el texto de ejemplo, «gato» queda en dos piezas (`_gat` y `o`) y «murciélago», que no aparece en el texto, queda letra por letra. El `_` marca dónde empieza una palabra. El 0 es para lo que no conoce.

**Qué le falta para usarse de verdad:** empezar de bytes, para que nada quede en 0; aprender decenas de miles de piezas, no 20; y muchísimo más texto.

Para leer más: [Sennrich y otros, 2016](https://arxiv.org/abs/1508.07909), que llevó esta idea a la traducción automática, y [Petrov y otros, 2023](https://arxiv.org/abs/2305.15425), sobre por qué unos idiomas gastan más tokens que otros.
