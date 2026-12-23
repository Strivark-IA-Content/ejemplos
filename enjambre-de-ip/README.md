# Enjambre de IP de la misma subred

Muchas direcciones de una misma red te hacen pocas peticiones cada una. El límite por IP no lo ve, porque ninguna se pasa. La solución: contar también por red.

```
python cubeta_por_red.py
```

Sin instalar nada. Prueba 200 direcciones con 5 peticiones cada una, todas de golpe:

| | Solo por IP | Por IP y por red |
|---|---|---|
| Todas en la misma red (/24 en IPv4, /64 en IPv6) | pasan 1000 | pasan 60 |
| Cada una en una red distinta | pasan 1000 | pasan 1000 |

Probamos los mismos límites en nginx 1.24 y dieron las mismas cifras.

## Qué hacer, en orden

1. **Mira tu registro:** `python agrupa.py access.log` muestra las redes con más peticiones y cuántas IP usó cada una. Corre en tu máquina: no subas el registro a un chat de IA, porque trae datos de personas y a veces contraseñas o tokens.
2. **Limita por red:** `nginx.conf` trae los dos límites. Viene en modo de ensayo, que anota pero no frena.
3. **Si no basta, bloquea por un rato** en el firewall (nftables o ipset, con caducidad), antes de que la petición llegue a tu programa. CrowdSec lo automatiza con el escenario [ban-defcon-drop_range](https://app.crowdsec.net/hub/author/crowdsecurity/configurations/ban-defcon-drop_range): hay que instalarlo, agregar un perfil para rangos y activar `reprocess`.
4. **Si te llenaron la conexión,** nada de esto alcanza: se frena con tu proveedor o una CDN.

## Cuidado

- **También frena a gente que no hizo nada.** En la prueba, un vecino de la misma red recibe 429. En redes de celular, mucha gente comparte pocas direcciones.
- **El tamaño de la red importa.** Si el enjambre está repartido, un /24 no lo ve: prueba con /16, o con /56 y /48 en IPv6. Entre más grande la red, más gente queda dentro.
- **Si llegan de miles de redes,** pon una verificación, limita por cuenta a quien ya inició sesión y protege lo más caro, como las búsquedas.

**Qué le falta para producción:** ponerle tope y caducidad a la tabla de `cubeta_por_red.py`, y compartirla si tienes varios servidores.

## Casos reales

- [Brain Baking, octubre de 2025](https://brainbaking.com/post/2025/10/the-internet-is-no-longer-a-safe-haven/): las direcciones cambiaban, el rango no. Bloquear el /16 lo frenó al momento, aunque el autor avisa que no basta.
- [LWN, febrero de 2025](https://lwn.net/Articles/1008897/): millones de direcciones, con dos o tres visitas por semana cada una.
