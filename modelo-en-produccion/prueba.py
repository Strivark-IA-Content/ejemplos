"""El modelo que salía perfecto en el notebook y falla en producción.
Datos inventados: 6,000 clientes; hay que adivinar quién va a cancelar su suscripción."""
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import recall_score, accuracy_score

azar = np.random.default_rng(7)


def clientes(n):
    """Cada cliente tiene dos datos que sí conoces hoy y uno que solo existe cuando ya canceló."""
    meses = azar.integers(1, 37, n)          # antigüedad
    uso = azar.normal(10, 4, n).clip(0)      # horas de uso al mes
    riesgo = 1 / (1 + np.exp(0.10 * meses + 0.32 * uso - 3.4))
    cancela = azar.random(n) < riesgo
    # el equipo de soporte llena esta casilla DESPUÉS de la cancelación
    motivo = np.where(cancela, azar.random(n) < 0.97, azar.random(n) < 0.01).astype(int)
    return meses, uso, motivo, cancela.astype(int)


def mide(modelo, X, y):
    p = modelo.predict(X)
    return f"acierta {accuracy_score(y, p):.0%} · detecta {recall_score(y, p):.0%} de las cancelaciones"


# En el notebook: historial completo, con la casilla ya llena
m, u, motivo, y = clientes(6000)
corte = 4500
con_trampa = np.column_stack([m, u, motivo])
sin_trampa = np.column_stack([m, u])
A = LogisticRegression(max_iter=1000, class_weight="balanced").fit(con_trampa[:corte], y[:corte])
B = LogisticRegression(max_iter=1000, class_weight="balanced").fit(sin_trampa[:corte], y[:corte])

# En producción: clientes de hoy, nadie ha cancelado todavía, la casilla viene vacía
m2, u2, _, y2 = clientes(6000)
vacia = np.zeros(6000, int)

print("cancelan:", f"{y.mean():.0%}")
print("Con la casilla que delata")
print("  notebook:   ", mide(A, con_trampa[corte:], y[corte:]))
print("  producción: ", mide(A, np.column_stack([m2, u2, vacia]), y2))
print("Sin ella")
print("  notebook:   ", mide(B, sin_trampa[corte:], y[corte:]))
print("  producción: ", mide(B, np.column_stack([m2, u2]), y2))
