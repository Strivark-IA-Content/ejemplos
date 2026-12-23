# Corre: python3 prueba.py
import time

from cubeta import revisa

# Un programa manda 50 peticiones de golpe
r = [revisa("programa")[0] for _ in range(50)]
print("50 de golpe:", r.count(200), "pasan y", r.count(429), "reciben 429")

# Mientras tanto, Ana ni se entera: tiene su propia cubeta
print("Ana:", [revisa("ana")[0] for _ in range(3)])

# Tres segundos después volvieron tres fichas
time.sleep(3.05)
print("3 segundos después:", [revisa("programa")[0] for _ in range(5)])
