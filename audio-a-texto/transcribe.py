# Transcribe un audio en tu computadora, sin subirlo a ningún servicio.
# Corre: python3 transcribe.py junta.mp3
import sys

from faster_whisper import WhisperModel

archivo = sys.argv[1]

# "small" es un buen inicio para español. Si se equivoca mucho, prueba "medium".
modelo = WhisperModel("small", device="cpu", compute_type="int8")

# vad_filter quita los silencios, donde Whisper a veces inventa frases
segmentos, info = modelo.transcribe(archivo, language="es", vad_filter=True)

for s in segmentos:
    print(f"[{s.start:.0f}s] {s.text}")
