# El modelo que salía perfecto en el notebook

Un modelo acierta 99 % en la prueba y en producción no detecta ni un caso. La causa: una columna que solo se llena después de lo que quieres predecir (fuga de datos, o *data leakage*).

```
pip install numpy scikit-learn
python prueba.py
```

Lo que imprime:

| | Notebook | Producción |
|---|---|---|
| Con la columna que delata | detecta 97 % | detecta 0 % (y aun así acierta 75 %) |
| Sin ella | detecta 75 % | detecta 76 % |

Los clientes son inventados. «Detecta» es el *recall*: de cada 100 que cancelan, cuántos encuentra.

Los dos modelos usan `class_weight="balanced"`. Sin la columna también da falsas alarmas: acierta 75 % en total. Decide cuántas aguantas antes de usarlo.

**Qué le falta para producción:** separar por fechas en lugar de al azar, guardar la preparación de datos junto con el modelo y vigilar que los datos de entrada no cambien.
