# Límite de peticiones

Un programa que pregunta sin parar puede dejar sin servicio a todos. Esta es la solución clásica: una cubeta con fichas (*token bucket*).

1. Cada usuario tiene su cubeta, aquí con 10 fichas.
2. Cada petición gasta una.
3. Vuelve una ficha por segundo.
4. Si está vacía, contestas `429 Too Many Requests` y, en `Retry-After`, cuántos segundos faltan.

## Pruébalo

Solo necesitas Python 3:

```
python3 prueba.py
```

Debe salir:

```
50 de golpe: 10 pasan y 40 reciben 429
Ana: [200, 200, 200]
3 segundos después: [200, 200, 200, 429, 429]
```

## Los dos números que decides

- `cap`: cuántas peticiones aguanta de golpe.
- `recarga`: cuántas aguanta a ritmo constante.

Mide tu tráfico real antes de elegirlos.

## Lo que falta para producción

- Un candado (`threading.Lock`) si tu servidor usa varios hilos.
- Borrar las cubetas de quien ya no vuelve; si no, la memoria crece sin límite.
- Con varios servidores, guardar las fichas en un lugar común, como Redis.
- Un límite aparte por dirección IP para quien todavía no inicia sesión.

## Fuentes

- [RFC 6585, sección 4](https://www.rfc-editor.org/rfc/rfc6585): qué significan 429 y Retry-After.
- [Stripe: Scaling your API with rate limiters](https://stripe.com/blog/rate-limiters)
