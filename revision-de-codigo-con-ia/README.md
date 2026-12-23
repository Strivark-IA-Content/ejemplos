# Revisión de código con IA en el pull request

Una IA lee el cambio y comenta lo que parece un error. La decisión final es tuya. Este ejemplo usa Claude Code en GitHub Actions; hay otras opciones, como Copilot code review.

## Cómo se enciende

1. Entra a tu proyecto en la terminal y escribe `claude`.
2. Escribe `/install-github-app`.
3. Sigue la guía: instala la app, marca el flujo de revisión y elige tu plan de Claude o una llave de API.
4. Crea y une el pull request que te deja listo. Al unirlo, la revisión queda encendida.

Necesitas ser administrador del repositorio y tener [GitHub CLI](https://cli.github.com) con tu sesión iniciada.

El archivo [`claude-code-review.yml`](claude-code-review.yml) es el que queda en `.github/workflows/`, con un tope de 15 minutos que agregamos nosotros. Si usas tu plan en lugar de una llave, cambia la línea `anthropic_api_key` por `claude_code_oauth_token: ${{ secrets.CLAUDE_CODE_OAUTH_TOKEN }}`.

## Antes de encenderlo

- La llave va en los secretos de GitHub, nunca en el código.
- Lee los permisos que pide la app: varios son de lectura y escritura.
- Tiene costo: minutos de GitHub Actions (gratis en repositorios públicos), más tu saldo de API o el uso de tu plan.
- No revisa todo: se salta borradores, cambios triviales, pull requests donde ya comentó y los que llegan de copias (forks).

Fuente: [documentación de Claude Code](https://code.claude.com/docs/en/github-actions), consultada el 22 de diciembre de 2026.
