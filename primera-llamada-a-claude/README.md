# Tu primera llamada a la API de Claude

Una plática en la terminal, en menos de 30 líneas.

```
pip install anthropic
export ANTHROPIC_API_KEY="tu-llave"
python platica.py
```

En cada llamada mandas tres datos: `model` (quién contesta), `max_tokens` (cuánto puede escribir) y `messages` (la conversación completa). Por defecto, cada llamada empieza de cero: por eso mandas también lo que ya dijeron.

No agregues `temperature`, `top_p` ni `top_k`: desde la versión 2026-10-21 la API contesta error 400, y la librería de Python ya no los reconoce (`TypeError`). El tono se pide con palabras, en `system`.

Usarla cuesta: se cobra por los tokens que entran y los que salen.

Documentación: https://platform.claude.com/docs/en/build-with-claude/working-with-messages
