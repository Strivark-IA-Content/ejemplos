# Audio a texto, en tu máquina

Usa [faster-whisper](https://github.com/SYSTRAN/faster-whisper), una versión más rápida de [Whisper](https://github.com/openai/whisper), el modelo de reconocimiento de voz de código abierto de OpenAI.

## Pruébalo

Necesitas Python 3.9 o más reciente:

```
pip install -r requirements.txt
python3 transcribe.py junta.mp3
```

La primera vez descarga el modelo. Después funciona sin internet.

## Comprueba que nada sale

Desconecta el internet y vuelve a correrlo. Si transcribe, el audio no salió de tu máquina. Si marca un aviso de conexión, agrega `local_files_only=True` dentro de `WhisperModel(...)`.

## Tres cuidados

- En silencios o ruido, Whisper a veces inventa frases. El filtro ayuda, pero no las elimina.
- No distingue quién habla. Para eso se necesita otra herramienta (diarización).
- Revisa nombres y cifras antes de usar el texto.

Que sea local no te da permiso de grabar. Avisa antes; las reglas cambian según el país.
