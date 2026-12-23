"""Una plática con Claude desde la terminal. Escribe "salir" para terminar.
Antes: pip install anthropic, y guarda tu llave en la variable ANTHROPIC_API_KEY."""
import anthropic

cliente = anthropic.Anthropic()   # toma la llave de ANTHROPIC_API_KEY; nunca la escribas aquí
platica = []                      # cada llamada empieza de cero: la plática la llevas tú

while (texto := input("Tú: ").strip()) != "salir":
    if not texto:
        continue
    platica.append({"role": "user", "content": texto})
    r = cliente.messages.create(
        model="claude-opus-5-6",  # cámbialo por el modelo que te convenga
        max_tokens=4000,          # tope de lo que puede escribir, contando lo que piensa
        system="Contesta en español, en pocas frases.",
        messages=platica,         # va completa en cada llamada
    )
    platica.append({"role": "assistant", "content": r.content})

    print("Claude:", "".join(b.text for b in r.content if b.type == "text"))
    if r.stop_reason == "max_tokens":
        print("(Se quedó a medias: sube max_tokens.)")
    print(f"[entraron {r.usage.input_tokens} tokens, salieron {r.usage.output_tokens}]")
